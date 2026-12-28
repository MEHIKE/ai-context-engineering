import { describe, it, expect } from "vitest";
import { cancel, type Mailer, type Order } from "./orderService";

function fakeMailer(): Mailer {
  const sent: number[] = [];
  return { sent, send: (orderId) => { sent.push(orderId); } };
}

describe("cancel", () => {
  it("sets status", () => {
    const mailer = fakeMailer();
    const order: Order = { id: 1, status: "NEW" };
    cancel(order, mailer);
    expect(order.status).toBe("CANCELLED");
  });
});
