# User story: order pricing

As a shopper, I want my order total calculated correctly so I pay the right amount.

## Existing rules
1. Subtotal = sum of (unit price x quantity).
2. Shipping is INR 99. It is free when the discounted subtotal is INR 1000 or more.
3. GST of 18% applies to the discounted subtotal (not to shipping, to keep the demo simple).

## New work: coupons
4. `SAVE10` gives 10% off the subtotal.
5. `FLAT200` gives INR 200 off, only when the subtotal is INR 1500 or more.
6. Coupon codes ignore case and surrounding spaces.
7. No coupon (None or empty) means no discount.
8. An unknown code, or `FLAT200` below the minimum, raises `ValueError`.
