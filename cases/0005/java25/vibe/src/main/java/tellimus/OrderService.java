package tellimus;

public class OrderService {
    private final Mailer mailer;

    public OrderService(Mailer mailer) {
        this.mailer = mailer;
    }

    public void cancel(Order order) {
        order.setStatus("CANCELLED");
        mailer.send(order.getId());
    }
}
