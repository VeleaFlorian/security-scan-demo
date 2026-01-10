const { exec } = require("child_process");

// "Backdoor-like" function: executes a shell command coming from outside.
// Safe test: we only demonstrate the primitive; do NOT run with dangerous input.
function runCommand(cmd) {
  exec(cmd, (err, stdout, stderr) => {
    if (err) console.error("ERR:", err.message);
    if (stderr) console.error("STDERR:", stderr.trim());
    if (stdout) console.log("STDOUT:", stdout.trim());
  });
}

// harmless demo command
runCommand("echo scanner-test");
