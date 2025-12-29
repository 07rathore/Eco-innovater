
function setupCustomDropdown(selectElement, allowCustom = false) {
    const wrapper = document.createElement('div');
    wrapper.classList.add('custom-dropdown');
    selectElement.parentNode.insertBefore(wrapper, selectElement);
    wrapper.appendChild(selectElement);

    const display = document.createElement('div');
    display.classList.add('custom-dropdown-display');
    
    const searchInput = document.createElement('input');
    searchInput.type = 'text';
    searchInput.classList.add('custom-dropdown-search');
    searchInput.placeholder = 'Select or type...';
    
    // Set initial display text
    const initialSelected = selectElement.options[selectElement.selectedIndex];
    if (initialSelected && initialSelected.value) {
        searchInput.value = initialSelected.text;
    }

    wrapper.appendChild(searchInput);

    const optionsContainer = document.createElement('div');
    optionsContainer.classList.add('custom-dropdown-options');
    wrapper.appendChild(optionsContainer);

    const options = Array.from(selectElement.options);

    function renderOptions(filter = '') {
        optionsContainer.innerHTML = '';
        const filteredOptions = options.filter(option => 
            option.text.toLowerCase().includes(filter.toLowerCase())
        );

        filteredOptions.forEach(option => {
            if(option.value === "") return;
            const optionDiv = document.createElement('div');
            optionDiv.classList.add('custom-dropdown-option');
            optionDiv.textContent = option.text;
            optionDiv.dataset.value = option.value;
            optionDiv.addEventListener('click', () => {
                selectElement.value = option.value;
                searchInput.value = option.text;
                optionsContainer.style.display = 'none';
                selectElement.dispatchEvent(new Event('change'));
            });
            optionsContainer.appendChild(optionDiv);
        });

        if (allowCustom && filter && !filteredOptions.some(o => o.text.toLowerCase() === filter.toLowerCase())) {
            const customOptionDiv = document.createElement('div');
            customOptionDiv.classList.add('custom-dropdown-option', 'custom-option');
            customOptionDiv.textContent = `Use "${filter}"`;
            customOptionDiv.addEventListener('click', () => {
                let existingOption = Array.from(selectElement.options).find(o => o.value.toLowerCase() === filter.toLowerCase());
                if (!existingOption) {
                    const newOption = new Option(filter, filter, true, true);
                    selectElement.add(newOption);
                }
                selectElement.value = filter;
                searchInput.value = filter;
                optionsContainer.style.display = 'none';
                selectElement.dispatchEvent(new Event('change'));
            });
            optionsContainer.appendChild(customOptionDiv);
        }
    }

    searchInput.addEventListener('input', () => {
        renderOptions(searchInput.value);
        optionsContainer.style.display = 'block';
    });

    searchInput.addEventListener('focus', () => {
        renderOptions(searchInput.value);
        optionsContainer.style.display = 'block';
    });
    
    document.addEventListener('click', (e) => {
        if (!wrapper.contains(e.target)) {
            optionsContainer.style.display = 'none';
            // If custom input is not finalized, revert to selection
            const selectedOption = Array.from(selectElement.options).find(o => o.selected);
            if(selectedOption && selectedOption.value) {
                searchInput.value = selectedOption.text;
            } else if (!allowCustom) {
                searchInput.value = '';
            }
        }
    });

    selectElement.style.display = 'none';
    renderOptions();
}
