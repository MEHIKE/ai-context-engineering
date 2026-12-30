package tellimus;

import java.util.ArrayList;
import java.util.List;

class FakeMailer implements Mailer {
    final List<Integer> sent = new ArrayList<>();

    @Override
    public void send(int orderId) {
        sent.add(orderId);
    }
}
