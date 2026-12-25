
// Confirm before deleting an expense
document.addEventListener("DOMContentLoaded", function () {

    const deleteForms = document.querySelectorAll(
        ".delete-btn"
    );

    deleteForms.forEach(function (button) {
        button.addEventListener("click", function (event) {

            const confirmDelete = confirm(
                "Are you sure you want to delete this expense?"
            );

            if (!confirmDelete) {
                event.preventDefault();
            }

        });
    });

});
