function average(values){
  if (!Array.isArray(values)) {
    throw new TypeError("values must be an array");
  }
  if (!values.every(Number.isFinite)) {
    throw new TypeError("values must contain only finite numbers");
  }
  if (values.length === 0) {
    return 0;
  }
  const sum = values.reduce((acc, num) => acc + num, 0);
  return sum / values.length;
}

// convert a temperature from celesius to fahrenheit
function celsiusToFahrenheit(celsius) {
  return (celsius * 9/5) + 32;
}



