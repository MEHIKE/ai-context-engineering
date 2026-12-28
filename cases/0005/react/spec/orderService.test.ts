import { describe, it, expect } from "vitest";
import { cancel, type Mailer, type Order } from "./orderService";

function fakeMailer(): Mailer {
  const sent: number[] = [];
  return { sent, send: (orderId) => { sent.push(orderId); } };
}

describe("tellimuse tühistamine (spec)", () => {
  it("R1: sets status and sends one email", () => {
    const mailer = fakeMailer();
    const order: Order = { id: 1, status: "NEW" };
    cancel(order, mailer);
    expect(order.status).toBe("CANCELLED");
    expect(mailer.sent).toEqual([1]);
  });

  it("R2: second cancel sends no email", () => {
    const mailer = fakeMailer();
    const order: Order = { id: 7, status: "PAID" };
    cancel(order, mailer);
    cancel(order, mailer);
    expect(mailer.sent).toEqual([7]);
  });

  it("R3: shipped order cannot be cancelled", () => {
    const mailer = fakeMailer();
    const order: Order = { id: 9, status: "SHIPPED" };
    expect(() => cancel(order, mailer)).toThrow();
  });
});
