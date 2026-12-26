document.addEventListener('DOMContentLoaded', function() {
    const display = document.getElementById('display');
    const buttons = document.querySelectorAll('.btn');
    let expression = '';

    buttons.forEach(btn => {
        btn.addEventListener('click', () => {
            const value = btn.dataset.value;
            const action = btn.dataset.action;
            if (action === 'clear') {
                expression = '';
                display.value = '';
            } else if (action === 'equals') {
                try {
                    // Replace ÷ and × symbols if present
                    const sanitized = expression.replace(/÷/g, '/').replace(/×/g, '*');
                    const result = Function('"use strict";return (' + sanitized + ')')();
                    display.value = result;
                    expression = result.toString();
                } catch (e) {
                    display.value = 'Error';
                    expression = '';
                }
            } else if (value) {
                expression += value;
                display.value = expression;
            }
        });
    });
});