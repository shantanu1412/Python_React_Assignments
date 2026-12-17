import {useState} from "react";

function AddStock({onAddStock}){

    const [symbol, setSymbol] = useState("");
    const [name, setName] = useState("");
    const [price, setPrice] = useState("");
    const [change, setChange] = useState("");

    function handleSubmit(e){
        e.preventDefault();

         const newStock = {
            id: Date.now(),
            symbol: symbol.trim().toUpperCase(),
            name: name.trim(),
            price: Number(price),
            change: Number(change)
        };

        onAddStock(newStock); // this sends the data to parent 

        setSymbol("");
        setName("");
        setPrice("");
        setChange("");
    }

    return(

        <form onSubmit={handleSubmit}>
            <input
                placeholder="Symbol"
                value={symbol}
                onChange={(event) => setSymbol(event.target.value)}
            />

            <input
                placeholder="Name"
                value={name}
                onChange={(event) => setName(event.target.value)}
            />

            <input
                type="number"
                placeholder="Price"
                value={price}
                onChange={(event) => setPrice(event.target.value)}
            />

            <input
                type="number"
                placeholder="Change"
                value={change}
                onChange={(event) => setChange(event.target.value)}
            />

            <button type="submit">Add Stock</button>
        </form>

    );

}

export default AddStock;