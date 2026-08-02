function startDetection() {

    let object = document.getElementById("searchInput").value;

    document.getElementById("currentSearch").innerHTML =
        object || "All Objects";

    document.getElementById("status").innerHTML = "Running";

    fetch("/set_search", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ search: object })
        })
        .catch(err => console.error("Search update failed:", err));
}