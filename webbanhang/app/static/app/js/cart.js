const addToCartBtns = document.getElementsByClassName("update-cart");

Array.from(addToCartBtns).forEach(element => {
    element.addEventListener('click', () => {
        const productId = element.dataset.product;
        const action = element.dataset.action;
        console.log("Product ID:", productId, "Action:", action);
        if (typeof user === 'undefined' || user === 'AnonymousUser' || user === '') {
            console.log('User:', user);
            console.log('User not logged in');
        } else {
            updateUserOrder(productId, action);
        }
    });
});

const updateUserOrder = (productId, action) => {
    const url = '{% url "update_item" %}';
    fetch(url, {
        method: "POST",
        headers: {
            "Content-Type": "application/json; charset=UTF-8",
            'X-CSRFToken': csrftoken,
        },
        body: JSON.stringify({
            'productId': productId,
            'action': action
        }),
    })
        .then((response) => {
            if (!response.ok) {
                throw new Error(`HTTP error! Status: ${response.status}`);
            }
            return response.json();
        })
        .then((data) => {
            console.log('Response:', data);
            if (data.message) {
                alert(data.message);
            }
            location.reload();
        })
        .catch(error => {
            console.error('Error:', error);
            alert('Có lỗi xảy ra khi cập nhật giỏ hàng. Vui lòng thử lại.');
        });
};