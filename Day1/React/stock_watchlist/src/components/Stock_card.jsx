import style from './Stock_card.module.css';

function Stock_card({ stocks,onRemoveStock }) {
    return (
        <div className={style.stock_container}>
            {stocks.map((stock) => (
                <div className={style.stock_card} key={stock.id}>
                    <h2>{stock.symbol}</h2>
                    <h3>{stock.name}</h3>

                    <p>Price: ₹{stock.price.toFixed(2)}</p>

                    <p className={stock.change >= 0 ? style.positive : style.negative}>
                        Change: {stock.change >= 0 ? "▲" : "▼"} {Math.abs(stock.change)}%
                    </p>

                    <button onClick={() => onRemoveStock(stock.id)}>
                        Remove
                    </button>
                </div>
            ))}
        </div>

    );
}

export default Stock_card;
