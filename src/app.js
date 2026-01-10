// src/app.js
const { exec } = require("child_process");

function run(userInput) {
  // DANGEROUS PATTERN: shell command built from input (command injection risk)
  exec(`echo ${userInput}`, (err, stdout) => {
    if (err) console.error(err);
    else console.log(stdout);
  });
}

run(process.argv[2] || "hello");
