<script lang="ts">
	import { onMount } from "svelte";
	import { cart, setCart, type CartItem } from "$lib/cartStore";
	import ProductCard from "$lib/components/ProductCard.svelte";
	import ProductModal from "$lib/components/ProductModal.svelte";
	import DeleteModal from "$lib/components/DeleteModal.svelte";

	interface Product {
		id: number;
		name: string;
		description: string;
		price: number;
		category: string;
		stock: number;
		image_url?: string;
	}

	let products: Product[] = $state([]);
	let searchTerm = $state("");
	let showModal = $state(false);
	let showDeleteModal = $state(false);
	let selectedProduct: Product | null = $state(null);
	let modalMode: "add" | "edit" | "view" = $state("add");

	// API base URL - adjust this to match your FastAPI backend
	const API_BASE = "http://localhost:8000";

	let isLoadingCart = $state(false);

	async function loadCart() {
		isLoadingCart = true;
		try {
			const res = await fetch(`${API_BASE}/cart/`);
			if (res.ok) {
				const cartData = await res.json();
				// Force cart update by creating new array reference
				setCart([...cartData]);
			}
		} catch (e) {
			console.error('Failed to load cart', e);
		} finally {
			isLoadingCart = false;
		}
	}

	onMount(async () => {
		await loadProducts();
		await loadCart();
	});

	async function loadProducts() {
		try {
			const response = await fetch(`${API_BASE}/products/`);
			if (response.ok) {
				const newProducts = await response.json();
				// Force reactivity by creating a completely new array
				products = newProducts.map(p => ({...p}));
			}
		} catch (error) {
			console.error("Failed to load products:", error);
			// Add some mock data for testing when backend is not available
			products = [
				{
					id: 999,
					name: "MOCK DATA - Backend not connected",
					description: "This is mock data, backend connection failed",
					price: 0.0,
					category: "Error",
					stock: 0,
				},
			];
			await loadCart(); // refresh cart counts
		}
	}

	function openAddModal() {
		selectedProduct = null;
		modalMode = "add";
		showModal = true;
	}

	function openEditModal(product: Product) {
		selectedProduct = product;
		modalMode = "edit";
		showModal = true;
	}

	function openViewModal(product: Product) {
		selectedProduct = product;
		modalMode = "view";
		showModal = true;
	}

	function openDeleteModal(product: Product) {
		selectedProduct = product;
		showDeleteModal = true;
	}

	function closeModal() {
		showModal = false;
		selectedProduct = null;
	}

	function closeDeleteModal() {
		showDeleteModal = false;
		selectedProduct = null;
	}

	async function handleSave() {
		await loadProducts();
		closeModal();
	}

	async function handleDelete() {
		if (selectedProduct) {
			try {
				const response = await fetch(
					`${API_BASE}/products/${selectedProduct.id}`,
					{
						method: "DELETE",
					},
				);
				if (response.ok) {
					await loadProducts();
				}
			} catch (error) {
				console.error("Failed to delete product:", error);
			}
		}
		closeDeleteModal();
	}

	// Filter products based on search term
	const filteredProducts = $derived(
		products.filter(
			(product) =>
				product.name?.toLowerCase().includes(searchTerm.toLowerCase()) ||
				product.description?.toLowerCase().includes(searchTerm.toLowerCase()) ||
				product.category?.toLowerCase().includes(searchTerm.toLowerCase()),
		),
	);

	async function addProductToCart(product: Product) {
		// Optimistically update UI immediately
		const currentProduct = products.find(p => p.id === product.id);
		if (currentProduct && currentProduct.stock > 0) {
			// Update product in UI immediately
			currentProduct.stock = Math.max(0, currentProduct.stock - 1);
			currentProduct.in_cart = (currentProduct.in_cart || 0) + 1;
			products = [...products]; // Force reactivity
			
			// Update cart immediately
			const currentCart = structuredClone($cart);
			const existingItem = currentCart.find(item => item.product_id === product.id);
			if (existingItem) {
				existingItem.quantity += 1;
			} else {
				currentCart.push({
					product_id: product.id,
					name: product.name,
					price: product.price,
					quantity: 1
				});
			}
			setCart([...currentCart]);
		}

		try {
			const res = await fetch(`${API_BASE}/cart/`, {
				method: 'POST',
				headers: { 'Content-Type': 'application/json' },
				body: JSON.stringify({ product_id: product.id, delta: 1 })
			});
			
			if (!res.ok) {
				// Rollback optimistic update on error
				await loadCart();
				await loadProducts();
				console.error('Cart update failed:', res.status, res.statusText);
			}
		} catch (e) {
			// Rollback optimistic update on error
			await loadCart();
			await loadProducts();
			console.error('Failed to add to cart', e);
		}
	}

	async function removeOneFromCart(item: CartItem) {
		// Optimistically update UI immediately
		const currentCart = structuredClone($cart);
		const cartItemIndex = currentCart.findIndex(cartItem => cartItem.product_id === item.product_id);
		
		if (cartItemIndex >= 0) {
			const cartItem = currentCart[cartItemIndex];
			if (cartItem.quantity > 1) {
				cartItem.quantity -= 1;
			} else {
				currentCart.splice(cartItemIndex, 1);
			}
			setCart([...currentCart]);
			
			// Update product stock and in_cart immediately
			const currentProduct = products.find(p => p.id === item.product_id);
			if (currentProduct) {
				currentProduct.stock += 1;
				currentProduct.in_cart = Math.max(0, (currentProduct.in_cart || 0) - 1);
				products = [...products]; // Force reactivity
			}
		}

		try {
			const res = await fetch(`${API_BASE}/cart/`, {
				method: 'POST',
				headers: { 'Content-Type': 'application/json' },
				body: JSON.stringify({ product_id: item.product_id, delta: -1 })
			});
			
			if (!res.ok) {
				// Rollback optimistic update on error
				await loadCart();
				await loadProducts();
				console.error('Cart update failed:', res.status, res.statusText);
			}
		} catch (e) { 
			// Rollback optimistic update on error
			await loadCart();
			await loadProducts();
			console.error('Failed to remove from cart', e); 
		}
	}
</script>

<svelte:head>
	<title>Product Management</title>
</svelte:head>

<main class="min-h-screen bg-white">
	<!-- Main container - responsive design -->
	<div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 xl:px-40 py-5">
		<!-- Page title -->
		<h1 class="text-xl text-black mb-6 sm:mb-8 lg:mb-12 font-normal">Product Management</h1>

		<!-- Header section with search and add button -->
		<div class="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 sm:gap-0 mb-6">
			<!-- Search bar -->
			<div class="relative flex-1 sm:flex-none">
				<input
					type="text"
					bind:value={searchTerm}
					placeholder="Search products..."
					class="w-full sm:w-80 lg:w-96 h-8 pl-9 pr-4 text-xs bg-[#F3F3F5] rounded-md placeholder-black border-0 focus:outline-none"
				/>
				<svg
					class="absolute left-3 top-2 w-3.5 h-3.5 text-black"
					fill="none"
					stroke="currentColor"
					viewBox="0 0 24 24"
				>
					<circle cx="11" cy="11" r="8"></circle>
					<path d="21 21l-4.35-4.35"></path>
				</svg>
			</div>

			<!-- Add Product button -->
			<button
				onclick={openAddModal}
				class="bg-[#030213] hover:bg-[#1a1a2e] text-white px-4 py-2 rounded-md text-xs font-medium flex items-center gap-2 transition-colors duration-200"
			>
				Add Product
				<svg
					class="w-3.5 h-3.5"
					fill="none"
					stroke="currentColor"
					viewBox="0 0 24 24"
				>
					<line x1="12" y1="5" x2="12" y2="19"></line>
					<line x1="5" y1="12" x2="19" y2="12"></line>
				</svg>
			</button>
		</div>

		<!-- Products grid - responsive design -->
		<div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-4 sm:gap-6">
			{#each filteredProducts as product (product.id)}
					<ProductCard
						{product}
						onEdit={() => openEditModal(product)}
						onDelete={() => openDeleteModal(product)}
						onView={() => openViewModal(product)}
						on:addToCart={(e) => addProductToCart(e.detail.product)}
					/>
			{/each}
		</div>

		<!-- Show message when no products found -->
		{#if filteredProducts.length === 0}
			<div class="text-center py-16">
				<p class="text-gray-500 text-lg">
					{searchTerm
						? "No products found matching your search."
						: "No products available. Add your first product!"}
				</p>
			</div>
		{/if}
	</div>
</main>

<!-- Floating Cart Panel -->
<div class="fixed bottom-4 left-4 w-64 bg-white border border-black/10 rounded-lg shadow-lg p-4 flex flex-col gap-3 max-h-80 overflow-y-auto">
	<div class="flex items-center justify-between">
		<h2 class="text-sm font-semibold">Cart</h2>
		{#if isLoadingCart}<span class="text-xs text-gray-500">Loading...</span>{/if}
	</div>
	<div class="space-y-2">
		{#if $cart.length === 0}
			<p class="text-xs text-gray-500">Your cart is empty.</p>
		{:else}
			{#each $cart as item (item.product_id)}
				<div class="flex items-center justify-between gap-2 text-xs">
					<div class="flex-1 truncate">
						{item.name}
						<span class="text-gray-500">x{item.quantity}</span>
					</div>
					<div class="flex items-center gap-1">
						<button
							class="px-2 py-0.5 bg-gray-200 rounded hover:bg-gray-300"
							aria-label="Remove one"
							onclick={() => removeOneFromCart(item)}
						>-</button>
						<span class="font-medium">${(item.price * item.quantity).toFixed(2)}</span>
					</div>
				</div>
			{/each}
			<hr class="border-gray-200" />
			<div class="flex justify-between text-xs font-medium">
				<span>Total</span>
				<span>${$cart.reduce((sum, i) => sum + i.price * i.quantity, 0).toFixed(2)}</span>
			</div>
		{/if}
	</div>
</div>

<!-- Product Modal (Add/Edit/View) -->
{#if showModal}
	<ProductModal
		product={selectedProduct}
		mode={modalMode}
		{API_BASE}
		onClose={closeModal}
		onSave={handleSave}
	/>
{/if}

<!-- Delete Confirmation Modal -->
{#if showDeleteModal}
	<DeleteModal
		product={selectedProduct}
		onClose={closeDeleteModal}
		onConfirm={handleDelete}
	/>
{/if}
