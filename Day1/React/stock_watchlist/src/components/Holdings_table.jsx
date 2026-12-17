import {holdings} from '../data/holdings';
import {stocks} from '../data/stocks';
import style from './Holding_stocks.module.css';

function Holding_stocks(){



const Hold_stocks = holdings.map((hold)=>{

    const stock = stocks.find((item)=>{
        return item.symbol === hold.symbol
    })

    return{
        ...hold,
        currentPrice : stock.price
       

    };
    

});

const totals = Hold_stocks.reduce(
    (total,holding)=>{
        const invested = holding.quantity*holding.avgPrice

        const market = holding.quantity*holding.currentPrice

         total.invested += invested;
            total.market += market;

        return total
    },
    {
        invested :0 ,
        market :0
    }
);

   const totalPandL = totals.market - totals.invested;

   const totalPnLPercent =
        totals.invested > 0
            ? (totalPandL / totals.invested) * 100
            : 0;


return (
    <div className = {style.holding_container}>
         <h2>My Holdings</h2>
        <table>
            <thead>
                    <tr>
                        <th>Symbol</th>
                        <th>Quantity</th>
                        <th>Avg Price</th>
                        <th>Current Price</th>
                        <th>Invested Value</th>
                        <th>Market Value</th>
                        <th>P&L</th>
                        <th>P&L %</th>
                    </tr>
                </thead>
            
            <tbody>
                {Hold_stocks.map((holding) => {

                        const invested =
                            holding.quantity * holding.avgPrice;

                        const market =
                            holding.quantity * holding.currentPrice;

                        const pnl = market - invested;

                        const pnlPercent =
                            invested > 0
                                ? (pnl / invested) * 100
                                : 0;

                        return (
                            <tr key={holding.symbol}>
                                <td>{holding.symbol}</td>
                                <td>{holding.quantity}</td>
                                <td>₹{holding.avgPrice.toFixed(2)}</td>
                                <td>₹{holding.currentPrice.toFixed(2)}</td>
                                <td>₹{invested.toFixed(2)}</td>
                                <td>₹{market.toFixed(2)}</td>

                                <td className={
                                    pnl >= 0 ? style.profit : style.loss
                                }>
                                    ₹{pnl.toFixed(2)}
                                </td>

                                <td className={
                                    pnl >= 0 ? style.profit : style.loss
                                }>
                                    {pnlPercent.toFixed(2)}%
                                </td>
                            </tr>
                        );
                    })}

                     <tr>
                        <th colSpan="4">Total</th>
                        <th>₹{totals.invested.toFixed(2)}</th>
                        <th>₹{totals.market.toFixed(2)}</th>

                        <th className={
                            totalPandL >= 0 ? style.profit : style.loss
                        }>
                            ₹{totalPandL.toFixed(2)}
                        </th>

                        <th className={
                            totalPandL >= 0 ? style.profit : style.loss
                        }>
                            {totalPnLPercent.toFixed(2)}%
                        </th>
                    </tr>
            

            </tbody>
        </table>


    </div>

);

}


export default Holding_stocks;