(function () {
    const tableBody = document.querySelector('#items-table tbody');
    const totalFormsInput = document.getElementById('id_items-TOTAL_FORMS');
    const addButton = document.getElementById('add-item');
    const template = document.getElementById('empty-form-template');
    const invoiceTotalElement = document.getElementById('invoice-total');

    if (!tableBody || !totalFormsInput || !template) {
        return;
    }

    function updateLineTotal(row) {
        const quantity = parseFloat(row.querySelector('input[name$="-quantity"]').value || 0);
        const unitPrice = parseFloat(row.querySelector('input[name$="-unit_price"]').value || 0);
        const total = quantity * unitPrice;
        row.querySelector('.line-total').textContent = total.toFixed(2);
        updateInvoiceTotal();
    }

    function updateInvoiceTotal() {
        let total = 0;
        tableBody.querySelectorAll('.item-row').forEach((row) => {
            const rowTotal = parseFloat(row.querySelector('.line-total').textContent || 0);
            const deleteInput = row.querySelector('input[type="checkbox"][name$="-DELETE"]');
            if (!deleteInput || !deleteInput.checked) {
                total += rowTotal;
            }
        });
        invoiceTotalElement.textContent = total.toFixed(2);
    }

    function attachRowListeners(row) {
        const stoneSelect = row.querySelector('select[name$="-stone_type"]');
        const quantityInput = row.querySelector('input[name$="-quantity"]');
        const unitPriceInput = row.querySelector('input[name$="-unit_price"]');
        const deleteInput = row.querySelector('input[type="checkbox"][name$="-DELETE"]');

        [quantityInput, unitPriceInput].forEach((input) => {
            if (input) {
                input.addEventListener('input', () => updateLineTotal(row));
            }
        });

        if (deleteInput) {
            deleteInput.addEventListener('change', updateInvoiceTotal);
        }

        if (stoneSelect) {
            stoneSelect.addEventListener('change', () => {
                const selectedOption = stoneSelect.options[stoneSelect.selectedIndex];
                const text = selectedOption.text || '';
                const match = text.match(/\((\d+(?:\.\d+)?)\)$/);
                if (match && unitPriceInput && !unitPriceInput.value) {
                    unitPriceInput.value = match[1];
                }
                const descriptionInput = row.querySelector('input[name$="-description"]');
                if (descriptionInput && !descriptionInput.value && selectedOption.value) {
                    descriptionInput.value = text.replace(/\s*\([^)]*\)$/, '');
                }
                updateLineTotal(row);
            });
        }

        updateLineTotal(row);
    }

    addButton.addEventListener('click', () => {
        const formCount = parseInt(totalFormsInput.value, 10);
        const html = template.innerHTML.replace(/__prefix__/g, formCount);
        const row = document.createElement('tbody');
        row.innerHTML = html.trim();
        const newRow = row.firstElementChild;
        tableBody.appendChild(newRow);
        totalFormsInput.value = formCount + 1;
        attachRowListeners(newRow);
    });

    tableBody.querySelectorAll('.item-row').forEach(attachRowListeners);
})();
