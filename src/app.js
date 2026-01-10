function demo(userInput) {
  // intentionally suspicious for testing the scanners (we'll remove later)
  return eval(userInput);
}

console.log(demo("1+1"));
