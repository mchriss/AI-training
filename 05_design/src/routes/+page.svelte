<script lang="ts">
	import { onMount } from "svelte";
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

	onMount(async () => {
		await loadProducts();
	});

	async function loadProducts() {
		try {
			const response = await fetch(`${API_BASE}/products/`);
			if (response.ok) {
				products = await response.json();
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
