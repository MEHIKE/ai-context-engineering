/*
 * Shared self-checking quiz widget and progress store. Used by every lesson in this workspace.
 *
 * Markup:
 *   <div class="quiz" data-correct="C" data-why="Explanation shown after answering.">
 *     <p class="q">Question text</p>
 *     <ol>
 *       <li><button data-answer="A">Option</button></li>
 *       ...
 *     </ol>
 *     <div class="feedback"></div>
 *   </div>
 *
 * After an answer the widget disables all buttons, marks the chosen one green or red,
 * marks the correct one green, and shows the explanation. It also fires a
 * "quiz:answered" event on the .quiz element with detail.ok set to true or false.
 *
 * Progress is stored only in this browser (localStorage, key KEY). A lesson page (file name
 * starts with four digits) marks itself visited and stores each answered quiz, so a reload
 * shows the answered quizzes as answered. window.Edenemine exposes load() and reset() for index.html.
 */
(function () {
  var KEY = 'ai-kontekst:edenemine:v1';
  var page = (location.pathname.split('/').pop() || '').replace(/\.html$/, '');
  var isLesson = /^\d{4}-/.test(page);

  function load() {
    try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { return {}; }
  }

  function save(state) {
    try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (e) { /* storage blocked: quizzes still work */ }
  }

  function reset() {
    try { localStorage.removeItem(KEY); } catch (e) { /* nothing to remove */ }
  }

  window.Edenemine = { KEY: KEY, load: load, reset: reset };

  var state = load();
  var lesson = null;
  if (isLesson) {
    lesson = state[page] || { visited: false, total: 0, quizzes: {} };
    lesson.visited = true;
    lesson.total = document.querySelectorAll('.quiz').length;
    state[page] = lesson;
    save(state);
  }

  function initQuiz(quiz, n) {
    var buttons = quiz.querySelectorAll('button[data-answer]');
    var correct = quiz.dataset.correct;
    var feedback = quiz.querySelector('.feedback');

    function show(answer) {
      var ok = answer === correct;

      buttons.forEach(function (b) { b.disabled = true; });
      var chosen = quiz.querySelector('button[data-answer="' + answer + '"]');
      if (chosen) { chosen.classList.add(ok ? 'right' : 'wrong'); }

      if (!ok) {
        var right = quiz.querySelector('button[data-answer="' + correct + '"]');
        if (right) { right.classList.add('right'); }
      }

      if (feedback) {
        feedback.textContent = (ok ? 'Õige. ' : 'Vale. ') + (quiz.dataset.why || '');
      }
      return ok;
    }

    if (lesson && lesson.quizzes[n]) { show(lesson.quizzes[n].a); }

    buttons.forEach(function (btn) {
      btn.addEventListener('click', function () {
        if (btn.disabled) { return; }
        var ok = show(btn.dataset.answer);

        if (lesson) {
          lesson.quizzes[n] = { a: btn.dataset.answer, ok: ok };
          save(state);
        }
        quiz.dispatchEvent(new CustomEvent('quiz:answered', { detail: { ok: ok } }));
      });
    });
  }

  document.querySelectorAll('.quiz').forEach(function (quiz, i) { initQuiz(quiz, String(i)); });
})();
