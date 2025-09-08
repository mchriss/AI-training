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
		product: Product | null;
		onClose: () => void;
		onConfirm: () => void;
	}

	let { product, onClose, onConfirm }: Props = $props();

	function handleOverlayClick(event: MouseEvent) {
		if (event.target === event.currentTarget) {
			onClose();
		}
	}
</script>

<!-- Modal Overlay -->
<div
	class="fixed inset-0 bg-white bg-opacity-80 flex items-center justify-center z-50"
	onclick={handleOverlayClick}
	onkeydown={(e) => e.key === "Escape" && onClose()}
	role="dialog"
	tabindex="-1"
	aria-modal="true"
	aria-labelledby="delete-modal-title"
>
	<!-- Modal Content - responsive -->
	<div class="bg-white rounded-lg shadow-xl w-full max-w-sm mx-4 p-6">
		<!-- Modal Header -->
		<div class="mb-4">
			<h3
				id="delete-modal-title"
				class="text-lg font-semibold text-gray-900 mb-2"
			>
				Delete Product
			</h3>
		</div>

		<!-- Modal Body -->
		<div class="mb-6">
			<p class="text-gray-700">
				Are you sure you want to delete "{product?.name}"? This action
				cannot be undone.
			</p>
		</div>

		<!-- Modal Actions -->
		<div class="flex items-center justify-end gap-3">
			<button
				onclick={onClose}
				class="px-4 py-2 text-[#030213] bg-white border border-gray-300 hover:bg-gray-50 rounded-lg font-medium transition-colors"
			>
				Cancel
			</button>
			<button
				onclick={onConfirm}
				class="px-4 py-2 bg-[#D4183D] hover:bg-red-700 text-white rounded-lg font-medium transition-colors"
			>
				Delete Product
			</button>
		</div>
	</div>
</div>
