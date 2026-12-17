import {useState} from "react";
import style from './sideToggle.module.css'

function SideToggle(){

    const [side , setSide] = useState("BUY");


    return(

        <div className={style.side_toggle}>

            <h2>Buy / Sell Toggle</h2>

            <button
                className={side === "BUY" ? style.selected : ""}
                onClick={() => setSide("BUY")}
            >
                Buy
            </button>

            <button
                className={side === "SELL" ? style.selected : ""}
                onClick={() => setSide("SELL")}
            >
                Sell
            </button>

            <p>You selected: {side}</p>

        </div>

    );
}

export default SideToggle;