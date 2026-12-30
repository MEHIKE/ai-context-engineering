package tellimus;

import static org.junit.jupiter.api.Assertions.assertEquals;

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
}
