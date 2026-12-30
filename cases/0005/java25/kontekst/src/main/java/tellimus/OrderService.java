package tellimus;

public class OrderService {
    private final Mailer mailer;

    public OrderService(Mailer mailer) {
        this.mailer = mailer;
    }

    public void cancel(Order order) {
        if ("CANCELLED".equals(order.getStatus())) {
            return;
        }
        order.setStatus("CANCELLED");
        mailer.send(order.getId());
    }
}
