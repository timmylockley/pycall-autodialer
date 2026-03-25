const API = "http://localhost:5000"

document.getElementById("file").addEventListener("change", async (e) => {
    const file = e.target.files[0]
    const formData = new FormData()
    formData.append("file", file)

    const res = await fetch(API + "/api/upload", {
        method: "POST",
        body: formData
    })

    const data = await res.json()
    alert("Uploaded " + data.count + " contacts")
})

async function start() {
    await fetch(API + "/api/start", { method: "POST" })
    alert("Auto dialing started")
}

async function stop() {
    await fetch(API + "/api/stop", { method: "POST" })
    alert("Stopped")
}
