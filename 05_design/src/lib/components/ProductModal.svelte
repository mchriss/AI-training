<script lang="ts">
	interface Product {
		id: number;
		name: string;
		description: string;
		price: number;
		category: string;
		stock: number;
		imag					<!-- Price and Stock in same row - responsive -->
					<div class="grid grid-cols-1 sm:grid-cols-2 gap-4 sm:gap-8">url?: string;
	}

	interface Props {
		product: Product | null;
		mode: "add" | "edit" | "view";
		API_BASE: string;
		onClose: () => void;
		onSave: () => void;
	}

	let { product, mode, API_BASE, onClose, onSave }: Props = $props();

	// Form state
	let formData = $state({
		name: product?.name || "",
		description: product?.description || "",
		price: product?.price || 0,
		stock: product?.stock || 0,
	});

	let isLoading = $state(false);
	let error = $state("");

	// Reset form when product changes
	$effect(() => {
		formData = {
			name: product?.name || "",
			description: product?.description || "",
			price: product?.price || 0,
			stock: product?.stock || 0,
		};
	});

	async function handleSubmit() {
		if (mode === "view") return;

		isLoading = true;
		error = "";

		try {
			const url =
				mode === "add"
					? `${API_BASE}/products/`
					: `${API_BASE}/products/${product?.id}`;

			const method = mode === "add" ? "POST" : "PUT";

			const response = await fetch(url, {
				method,
				headers: {
					"Content-Type": "application/json",
				},
				body: JSON.stringify(formData),
			});

			if (response.ok) {
				onSave();
			} else {
				const errorData = await response.json();
				error = errorData.detail || "An error occurred";
			}
		} catch (err) {
			error = "Failed to connect to the server";
		} finally {
			isLoading = false;
		}
	}

	function handleOverlayClick(event: MouseEvent) {
		if (event.target === event.currentTarget) {
			onClose();
		}
	}

	const modalTitle =
		mode === "add"
			? "Add New Product"
			: mode === "edit"
				? "Edit Product"
				: "Product Details";
</script>

<!-- Modal Overlay -->
<div
	class="fixed inset-0 bg-white bg-opacity-80 flex items-center justify-center z-50"
	onclick={handleOverlayClick}
	onkeydown={(e) => e.key === "Escape" && onClose()}
	role="dialog"
	tabindex="-1"
	aria-modal="true"
	aria-labelledby="modal-title"
>
	<!-- Modal Content - responsive design -->
	<div
		class="bg-white rounded-lg shadow-xl w-full max-w-md sm:max-w-lg mx-4 max-h-[90vh] overflow-y-auto"
	>
		<!-- Modal Header -->
		<div
			class="flex items-center justify-between p-6 border-b border-gray-200"
		>
			<h2 id="modal-title" class="text-xl font-semibold text-gray-900">
				{modalTitle}
			</h2>
			<button
				onclick={onClose}
				class="text-gray-400 hover:text-gray-600 transition-colors"
				aria-label="Close modal"
			>
				<svg
					class="w-6 h-6"
					fill="none"
					stroke="currentColor"
					viewBox="0 0 24 24"
				>
					<path
						stroke-linecap="round"
						stroke-linejoin="round"
						stroke-width="2"
						d="M6 18L18 6M6 6l12 12"
					></path>
				</svg>
			</button>
		</div>

		<!-- Modal Body -->
		<div class="p-6">
			{#if error}
				<div
					class="mb-4 p-3 bg-red-100 border border-red-400 text-red-700 rounded"
				>
					{error}
				</div>
			{/if}

			{#if mode === "view"}
				<!-- Product Details View (matches Figma design) -->
				<div class="space-y-6">
					<!-- Product Name -->
					<h3 class="text-xl font-medium text-gray-900">
						{product?.name}
					</h3>

					<!-- Description -->
					<p class="text-gray-700 leading-relaxed">
						{product?.description}
					</p>

					<!-- Separator -->
					<hr class="border-gray-200" />

					<!-- Product Information -->
					<div class="space-y-4">
						<!-- Price and Stock in same row -->
						<div class="grid grid-cols-2 gap-8">
							<!-- Price -->
							<div class="space-y-1">
								<span class="text-sm text-gray-600">Price:</span
								>
								<div class="text-sm font-medium text-[#030213]">
									$ {product?.price}
								</div>
							</div>
							<!-- Stock -->
							<div class="space-y-1">
								<span class="text-sm text-gray-600">Stock:</span
								>
								<div class="text-sm text-gray-900">
									{product?.stock} units
								</div>
							</div>
						</div>

						<!-- Product ID -->
						<div class="space-y-1">
							<span class="text-sm text-gray-600"
								>Product ID:</span
							>
							<div class="text-sm text-gray-900">
								{product?.id}
							</div>
						</div>
					</div>
				</div>
			{:else}
				<!-- Form for Add/Edit modes -->
				<form onsubmit={handleSubmit}>
					<!-- Product Name -->
					<div class="mb-4">
						<label
							for="name"
							class="block text-sm font-medium text-gray-700 mb-2"
						>
							Product Name
						</label>
						<input
							type="text"
							id="name"
							bind:value={formData.name}
							required
							placeholder={mode === "add"
								? "Enter product name"
								: ""}
							class="w-full px-3 py-2 bg-[#F3F3F5] border border-transparent rounded-lg focus:outline-none focus:ring-2 focus:ring-primary focus:border-transparent"
						/>
					</div>

					<!-- Description -->
					<div class="mb-4">
						<label
							for="description"
							class="block text-sm font-medium text-gray-700 mb-2"
						>
							Description
						</label>
						<textarea
							id="description"
							bind:value={formData.description}
							rows="3"
							required
							placeholder={mode === "add"
								? "Enter product description"
								: ""}
							class="w-full px-3 py-2 bg-[#F3F3F5] border border-transparent rounded-lg focus:outline-none focus:ring-2 focus:ring-primary focus:border-transparent"
						></textarea>
					</div>

					<!-- Price and Stock - responsive -->
					<div class="grid grid-cols-1 sm:grid-cols-2 gap-4 mb-6">
						<div>
							<label
								for="price"
								class="block text-sm font-medium text-gray-700 mb-2"
							>
								Price ($)
							</label>
							<input
								type="number"
								id="price"
								bind:value={formData.price}
								min="0"
								step="0.01"
								required
								placeholder={mode === "add" ? "0.00" : ""}
								class="w-full px-3 py-2 bg-[#F3F3F5] border border-transparent rounded-lg focus:outline-none focus:ring-2 focus:ring-primary focus:border-transparent"
							/>
						</div>
						<div>
							<label
								for="stock"
								class="block text-sm font-medium text-gray-700 mb-2"
							>
								Stock
							</label>
							<input
								type="number"
								id="stock"
								bind:value={formData.stock}
								min="0"
								required
								placeholder={mode === "add" ? "0" : ""}
								class="w-full px-3 py-2 bg-[#F3F3F5] border border-transparent rounded-lg focus:outline-none focus:ring-2 focus:ring-primary focus:border-transparent"
							/>
						</div>
					</div>

					<!-- Form Actions -->
					<div class="flex items-center justify-end gap-3">
						<button
							type="button"
							onclick={onClose}
							class="px-4 py-2 text-[#030213] bg-white border border-gray-300 hover:bg-gray-50 rounded-lg font-medium transition-colors"
						>
							Cancel
						</button>

						<button
							type="submit"
							disabled={isLoading}
							class="px-4 py-2 bg-[#030213] hover:bg-[#1a1a2e] text-white rounded-lg font-medium transition-colors disabled:opacity-50 disabled:cursor-not-allowed"
						>
							{#if isLoading}
								<svg
									class="animate-spin -ml-1 mr-3 h-5 w-5 text-white inline"
									xmlns="http://www.w3.org/2000/svg"
									fill="none"
									viewBox="0 0 24 24"
								>
									<circle
										class="opacity-25"
										cx="12"
										cy="12"
										r="10"
										stroke="currentColor"
										stroke-width="4"
									></circle>
									<path
										class="opacity-75"
										fill="currentColor"
										d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"
									></path>
								</svg>
								Saving...
							{:else}
								{mode === "add"
									? "Add Product"
									: "Update Product"}
							{/if}
						</button>
					</div>
				</form>
			{/if}
		</div>
	</div>
</div>
