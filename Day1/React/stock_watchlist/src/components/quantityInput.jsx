
import { useState } from "react";
import style from "./quantityInput.module.css";

function QuantityInput() {

    const [quantity, setQuantity] = useState(10);

    function handleChange(event) {
        const value = Number(event.target.value);
        setQuantity(value >= 1 ? value : 1);
    }

    return (
        <div className={style.quantity_input}>
            <h2>Quantity Input</h2>

            <input
                type="number"
                min="1"
                value={quantity}
                onChange={handleChange}
            />

            <p>Quantity: {quantity}</p>
        </div>
    );
}

export default QuantityInput;
