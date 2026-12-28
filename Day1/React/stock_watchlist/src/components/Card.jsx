import style from "../pages/TradesPage.module.css";

function Card({title , children}){

    return (
        <div className ={style.card}>
            <h3>{title}</h3>
              {children}

        </div>

    );

}

export default Card;