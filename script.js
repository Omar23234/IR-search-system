function search() {
    const query = document.getElementById("query").value;

    fetch("/search", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ query: query })
    })
    .then(response => response.json())
    .then(data => {
        document.getElementById("info").innerHTML =
            `<p>⏱ Time: ${data.time} sec | 📄 Results: ${data.count}</p>`;

        let output = "";
        data.results.forEach(item => {
            output += `
                <div class="result">
                    <p>${item.document}</p>
                    <p class="score">Score: ${item.score}</p>
                </div>
            `;
        });

        document.getElementById("results").innerHTML =
            output || "<p>No relevant documents found.</p>";
    });
}
