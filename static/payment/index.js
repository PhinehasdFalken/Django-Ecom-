document.getElementById("pay-button").addEventListener("click", function (e) {
  e.preventDefault();

  let form = document.getElementById("paymentForm");
  let formData = new FormData(form);

  fetch(form.action, {
    method: "POST",
    body: formData,
  })
    .then((response) => response.json())
    .then((data) => {
      if (data.access_code) {
        const popup = new PaystackPop();
        popup.resumeTransaction(data.access_code);
        // popup.on("success", function (transaction) {
        //   const verifyUrl = document.getElementById("verify-url").value;
        //   window.location.href =
        //     "${verifyUrl}?reference=${transaction.reference}";
        // });
      } else {
        alert("Error: " + data.error || "An unexpected error occured.");
      }
    })
    .catch((error) => {
      console.error("Error:", error);
    });
});
