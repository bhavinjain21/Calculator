import { useState } from "react";
import { calculate } from "../api";
 
export default function Calculator() {
  const [a, setA] = useState("");
  const [b, setB] = useState("");
  const [result, setResult] = useState(null);
 
  const handleCalc = async (op) => {
    try {
      const res = await calculate(op, a, b);
      setResult(res);
    } catch (err) {
      alert("Error: " + (err.response?.data?.detail || err.message));
    }
  };
 
  return (
    <div>
      <h1>Calculator</h1>
      <input
        type="number"
        value={a}
        onChange={(e) => setA(e.target.value)}
        placeholder="First number"
        className="border p-2 m-2"
      />
      <input
        type="number"
        value={b}
        onChange={(e) => setB(e.target.value)}
        placeholder="Second number"
        className="border p-2 m-2"
      />
      <div>
        <button onClick={() => handleCalc("add")}>ADD</button>
        <button onClick={() => handleCalc("subtract")}>SUBTRACT</button>
        <button onClick={() => handleCalc("multiply")}>MULTIPLY</button>
        <button onClick={() => handleCalc("divide")}>DIVIDE</button>
      </div>
      {result !== null && <p className="mt-4 text-lg">Result: {result}</p>}
    </div>
  );
}