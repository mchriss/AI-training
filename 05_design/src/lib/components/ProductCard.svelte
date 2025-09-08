<script lang="ts">
	interface Product {
		id: number;
		name: string;
		description: string;
		price: number;
		category: string;
		stock: number;
		image_url?: string;
	}

	interface Props {
		product: Product;
		onEdit: () => void;
		onDelete: () => void;
		onView: () => void;
	}

	let { product, onEdit, onDelete, onView }: Props = $props();
</script>

<!-- Product Card - responsive design while maintaining proportions -->
<div
	class="bg-white border border-black/10 rounded-xl p-4 group w-full aspect-[264.25/234.75] min-w-0"
>
	<!-- Product Info Section -->
	<div class="flex flex-col h-full">
		<!-- Product Title -->
		<h4 class="text-sm font-normal text-black leading-tight mb-4">
			{product.name}
		</h4>

		<!-- Product Description -->
		<div class="flex-1 mb-4">
			<p class="text-xs text-[#717182] leading-relaxed">
				{product.description}
			</p>
		</div>

		<!-- Price and Stock Row -->
		<div class="flex justify-between items-center mb-4">
			<span class="text-sm font-medium text-[#030213]"
				>${product.price}</span
			>
			<span class="text-xs text-[#717182]">Stock: {product.stock}</span>
		</div>

		<!-- Action Buttons Row -->
		<div class="flex gap-2">
			<!-- View Button -->
			<button
				onclick={onView}
				class="flex-1 flex items-center justify-center gap-1.5 bg-white border border-black/10 text-black px-3 py-2 rounded-md text-xs font-medium hover:bg-gray-50 transition-colors"
			>
				View
				<svg
					class="w-3.5 h-3.5"
					fill="none"
					stroke="currentColor"
					viewBox="0 0 24 24"
				>
					<path
						stroke-linecap="round"
						stroke-linejoin="round"
						stroke-width="2"
						d="M15 12a3 3 0 11-6 0 3 3 0 016 0z"
					></path>
					<path
						stroke-linecap="round"
						stroke-linejoin="round"
						stroke-width="2"
						d="M2.458 12C3.732 7.943 7.523 5 12 5c4.478 0 8.268 2.943 9.542 7-1.274 4.057-5.064 7-9.542 7-4.477 0-8.268-2.943-9.542-7z"
					></path>
				</svg>
			</button>

			<!-- Edit Button -->
			<button
				onclick={onEdit}
				class="flex-1 flex items-center justify-center gap-1.5 bg-white border border-black/10 text-black px-3 py-2 rounded-md text-xs font-medium hover:bg-gray-50 transition-colors"
			>
				Edit
				<svg
					class="w-3.5 h-3.5"
					fill="none"
					stroke="currentColor"
					viewBox="0 0 24 24"
				>
					<path
						stroke-linecap="round"
						stroke-linejoin="round"
						stroke-width="2"
						d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z"
					></path>
				</svg>
			</button>

			<!-- Delete Button -->
			<button
				onclick={onDelete}
				class="bg-[#D4183D] hover:bg-[#b91638] text-white p-2 rounded-md transition-colors"
				title="Delete Product"
			>
				<svg
					class="w-3.5 h-3.5"
					fill="none"
					stroke="currentColor"
					viewBox="0 0 24 24"
				>
					<polyline points="3,6 5,6 21,6"></polyline>
					<path
						d="M19,6v14a2,2,0,0,1-2,2H7a2,2,0,0,1-2-2V6m3,0V4a2,2,0,0,1,2-2h4a2,2,0,0,1,2,2V6"
					></path>
					<line x1="10" y1="11" x2="10" y2="17"></line>
					<line x1="14" y1="11" x2="14" y2="17"></line>
				</svg>
			</button>
		</div>
	</div>
</div>
