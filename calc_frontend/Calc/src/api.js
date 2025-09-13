import axios from 'axios';

const BASE_URL = "http://127.0.0.1:8000";

const calculate = async (operation, Num1, Num2) => {
    const response = await axios.get(`${BASE_URL}/${operation}`, { params: { Num1, Num2 } });
    return response.data.result;
};

export { calculate };