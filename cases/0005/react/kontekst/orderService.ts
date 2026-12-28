export interface Order {
  id: number;
  status: string;
}

export interface Mailer {
  sent: number[];
  send(orderId: number): void;
}

export function cancel(order: Order, mailer: Mailer): void {
  if (order.status === "CANCELLED") {
    return;
  }
  order.status = "CANCELLED";
  mailer.send(order.id);
}
