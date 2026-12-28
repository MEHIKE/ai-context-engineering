package tellimus;

import static org.junit.jupiter.api.Assertions.assertEquals;

import java.util.List;
import org.junit.jupiter.api.Test;

class OrderServiceTest {

    @Test
    void cancelSetsStatus() {
        FakeMailer mailer = new FakeMailer();
        OrderService svc = new OrderService(mailer);
        Order o = new Order(1, "NEW");
        svc.cancel(o);
        assertEquals("CANCELLED", o.getStatus());
    }

    @Test
    void cancelTwiceSendsNoSecondEmail() {
        FakeMailer mailer = new FakeMailer();
        OrderService svc = new OrderService(mailer);
        Order o = new Order(7, "PAID");
        svc.cancel(o);
        svc.cancel(o);
        assertEquals(List.of(7), mailer.sent);
    }
}
