## Summary

Implements shopping cart feature:

- Plus button on each product card to add to cart
- Floating cart panel bottom-left with line items, totals, decrement button
- Backend `CartItem` model & `/cart/` endpoints
- Product responses now include `in_cart`
- Stock decrements/increments as items are added/removed

## Endpoints Added

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /cart/ | List cart items |
| POST | /cart/ | Update cart `{ product_id, delta }` |

## Screenshots (optional)

Add screenshots or GIFs demonstrating add/remove workflow.

## Testing

1. Create a product with stock > 1
2. POST /cart { product_id, delta: 1 } multiple times
3. Verify product stock decreases and in_cart increases
4. POST /cart { product_id, delta: -1 } until removed
5. Confirm stock restored.

## Notes

No breaking changes to existing product CRUD besides added `in_cart` field in responses.