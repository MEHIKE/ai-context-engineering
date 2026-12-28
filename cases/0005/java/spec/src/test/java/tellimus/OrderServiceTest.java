package tellimus;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;

import java.util.List;
import org.junit.jupiter.api.Test;

class OrderServiceTest {

    @Test
    void r1CancelSetsStatusAndSendsOneEmail() {
        FakeMailer m = new FakeMailer();
        OrderService s = new OrderService(m);
        Order o = new Order(1, "NEW");
        s.cancel(o);
        assertEquals("CANCELLED", o.getStatus());
        assertEquals(List.of(1), m.sent);
    }

    @Test
    void r2SecondCancelNoEmail() {
        FakeMailer m = new FakeMailer();
        OrderService s = new OrderService(m);
        Order o = new Order(7, "PAID");
        s.cancel(o);
        s.cancel(o);
        assertEquals(List.of(7), m.sent);
    }

    @Test
    void r3ShippedCannotBeCancelled() {
        FakeMailer m = new FakeMailer();
        OrderService s = new OrderService(m);
        Order o = new Order(9, "SHIPPED");
        assertThrows(IllegalArgumentException.class, () -> s.cancel(o));
    }
}
