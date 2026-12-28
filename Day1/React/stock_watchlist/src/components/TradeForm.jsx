import { useState, useEffect } from "react";
import { stocks } from "../data/stocks";
import style from "./TradeForm.module.css"

function TradeForm({ onAddTrade, editingTrade, onCancelEdit }){

    const [symbol, setSymbol] = useState(stocks[0]?.symbol || "");
    const [side, setSide] = useState("BUY");
    const [quantity, setQuantity] = useState("");
    const [price, setPrice] = useState(
        stocks[0]?.price?.toString() || "");

    const [date, setDate] = useState(
        new Date().toISOString().slice(0, 10)
    );

    const [error, setError] = useState("");
    
        // Find selected stock
    const selectedStock = stocks.find(
        (stock) => stock.symbol === symbol
    );

    const tradeValue = Number(quantity) * Number(price);

    const brokerage = Math.max(tradeValue * 0.001, 20);

    const totalAmount = tradeValue + brokerage;


//fill form when editing trade
    useEffect(() => {
        if (editingTrade) {
            setSymbol(editingTrade.symbol);
            setSide(editingTrade.side);
            setQuantity(editingTrade.quantity.toString());
            setPrice(editingTrade.price.toString());
            setDate(editingTrade.date);
        }
    }, [editingTrade]);

      // Change selected stock
    function handleSymbolChange(event) {
        const selectedSymbol = event.target.value;
        setSymbol(selectedSymbol);

        const stock = stocks.find(
            (item) => item.symbol === selectedSymbol
        );

        setPrice(stock ? stock.price.toString() : "");
    }

     // Submit trade
    function handleSubmit(event) {
        event.preventDefault();

        if (Number(quantity) <= 0 || Number(price) <= 0) {
            setError("Quantity and Price must be greater than 0.");
            return;
        }

        setError("");

        const trade_data = {
            
            symbol,
            side,
            quantity: Number(quantity),
            price: Number(price),
            date,
            
        };

        onAddTrade(trade_data)

        //setOrders([...orders, newOrder]);

        // Clear quantity after submission
        setQuantity("");
    }

    function handleCancel(){

        setError("");
        onCancelEdit();

    }


    return(
         <div className={style.trade_container}>
            <h2>{editingTrade ? "Edit Trade" : "Trade Entry Form"}</h2>
             <p>Selected Stock: {selectedStock?.name || symbol}</p>

            <form className={style.trade_form} onSubmit={handleSubmit}>
                

                <label>Symbol:</label>
                
                <select value={symbol} onChange={handleSymbolChange}>
                    {stocks.map((stock) => (
                        <option key={stock.symbol} value={stock.symbol}>
                            {stock.symbol}
                        </option>
                    ))}
                </select>

                

                <label>Side:</label>
                <select
                    value={side}
                    onChange={(event) => setSide(event.target.value)}
                >
                    <option value="BUY">Buy</option>
                    <option value="SELL">Sell</option>
                </select>

                

                <label>Quantity:</label>
                <input
                    type="number"
                    value={quantity}
                    onChange={(event) => setQuantity(event.target.value)}
                />

                

                <label>Price:</label>
                <input
                    type="number"
                    value={price}
                    onChange={(event) => setPrice(event.target.value)}
                />

                <label>Date</label>
                <input
                  type= "date"
                  value ={date}
                  onChange = {(event)=> setDate(event.target.value)}
                ></input>

                

                
                

                {error && (
                    <p className={style.error} >{error}</p>
                )}

                <button className={style.submit_btn} type="submit">
                    {editingTrade ? "Update Trade" : "Submit Trade"}</button>

                {editingTrade && (
                    <button
                        type="button"
                        onClick={handleCancel}
                    >
                        Cancel
                    </button>
                )}
                

            </form>
            <h3>Trade Summary</h3>

            <div className={style.trade_summary}>
                <p>Trade Value: ₹{tradeValue.toFixed(2)}</p>
                <p>Brokerage: ₹{brokerage.toFixed(2)}</p>
                <p>Total Amount: ₹{totalAmount.toFixed(2)}</p>
            </div>

            {/*<hr />

            <h2>Orders List</h2>
            <div className={style.orders_container}>

            <table border="1" cellPadding="10">
                <thead>
                    <tr>
                        <th>ID</th>
                        <th>Symbol</th>
                        <th>Side</th>
                        <th>Quantity</th>
                        <th>Price</th>
                        <th>Trade Value</th>
                        <th>Brokerage</th>
                        <th>Total</th>
                    </tr>
                </thead>

                <tbody>
                    {orders.map((order) => (
                        <tr key={order.id}>
                            <td>{order.id}</td>
                            <td>{order.symbol}</td>
                            <td>{order.side}</td>
                            <td>{order.quantity}</td>
                            <td>{order.price.toFixed(2)}</td>
                            <td>{order.tradeValue.toFixed(2)}</td>
                            <td>{order.brokerage.toFixed(2)}</td>
                            <td>{order.totalAmount.toFixed(2)}</td>
                        </tr>
                    ))}
                </tbody>
            </table>
            </div>*/}

        </div>
    );
}

export default TradeForm;