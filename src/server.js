const express = require("express");
const axios = require("axios");

const app = express();
app.use(express.json());

app.get("/proxy", async (req, res) => {
  const url = req.query.url; // user-controlled
  const r = await axios.get(url); // SSRF risk
  res.send(r.data);
});

app.listen(3000);
