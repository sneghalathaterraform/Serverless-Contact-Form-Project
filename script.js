const form = document.getElementById("contactForm");

form.addEventListener("submit", async (e) => {

    e.preventDefault();

    const data = {
        name: document.getElementById("name").value,
        email: document.getElementById("email").value,
        message: document.getElementById("message").value
    };

    try {

        const response = await fetch("https://wownjtboi9.execute-api.us-east-1.amazonaws.com/contact", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify(data)

        });

        const result = await response.json();

        document.getElementById("responseMessage").innerText =
            result.message;

    } catch (error) {

        document.getElementById("responseMessage").innerText =
            "Error sending message";

    }

});