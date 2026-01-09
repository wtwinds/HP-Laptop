const ctx = document.getElementById('salesChart');

new Chart(ctx, {
    type: 'bar',
    data: {
        labels: ['Amazon', 'Flipkart', 'Meesho'],
        datasets: [{
            label: 'HP Laptop Sold',
            data: [95, 70, 40],
            borderWidth: 1
        }]
    },
    options: {
        responsive: true
    }
});
