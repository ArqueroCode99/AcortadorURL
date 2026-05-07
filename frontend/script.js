const form = document.getElementById("urlForm");

form.addEventListener("submit", async (e) => {

    e.preventDefault();

    const url = document.getElementById("urlInput").value;

    try {

        const response = await fetch(
            "http://localhost:8000/shorten",
            {
                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    url: url
                })
            }
        );

        const data = await response.json();

        document.getElementById("result").innerHTML = `
            <p>URL Acortada:</p>

            <a
                href="${data.short_url}"
                target="_blank"
            >
                ${data.short_url}
            </a>
        `;

    } catch (error) {

        console.error(error);

        alert("Error conectando con el backend");
    }
});