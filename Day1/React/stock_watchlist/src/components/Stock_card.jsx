import style from './Stock_card.module.css';

function Stock_card({ symbol,name,price,change }) {
    return (
        <div className={style.stock_card}>
             <h2>{symbol}</h2>
             <h3>{name}</h3>

            <p>Price: ₹{price.toFixed(2)}</p>

            <p className={change >= 0 ? style.positive : style.negative}>
             Change: {change >= 0 ? "▲" : "▼"} {Math.abs(change)}%
           </p>


        </div>

    );
}

export default Stock_card;
