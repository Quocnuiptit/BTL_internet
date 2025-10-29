fetch("http://127.0.0.1:5000/api/products", {
  method: "GET",
  credentials: "include"
})
  .then(res => res.json())
  .then(data => {
    const list = document.getElementById("product-list");
    data.forEach(p => {
      const li = document.createElement("li");
      li.textContent = `${p.name} - ${p.price} VND`;
      list.appendChild(li);
    });
  })
  .catch(err => console.error(err));
