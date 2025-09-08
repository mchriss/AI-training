import { writable } from 'svelte/store';

export interface CartItem {
  product_id: number;
  name: string;
  price: number;
  quantity: number;
}

export const cart = writable<CartItem[]>([]);

export function setCart(items: CartItem[]) {
  cart.set(items);
}
