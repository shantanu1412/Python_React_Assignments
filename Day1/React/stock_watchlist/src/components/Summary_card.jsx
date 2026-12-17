
import {
    getGainers,
    getLosers,
    averagePrice,
    highestPrice
} from "../utils/stockUtils";

import { stocks } from "../data/stocks";
import style from "./Summary_card.module.css";

function Summary_card() {

    return (
        <div className={style.summary_container}>

            <div className={style.summary_card}>
                <h3>Total Stocks:</h3>

                <p> {stocks.length}</p>

            </div>

         

        <div className={style.summary_card}>
            <h3>Highest Price</h3>
            <p>₹{highestPrice(stocks).toFixed(2)}</p>
        </div>

        <div className={style.summary_card}>
            <h3>Average Price</h3>
            <p>₹{averagePrice(stocks).toFixed(2)}</p>
        </div>

        <div className={style.summary_card}>
            <h3>Gainer Count</h3>
            <p>{getGainers(stocks).length}</p>
        </div>

        <div className={style.summary_card}>
            <h3>Loser Count</h3>
            <p>{getLosers(stocks).length}</p>
        </div>
         

        </div>
    );
}

export default Summary_card;
