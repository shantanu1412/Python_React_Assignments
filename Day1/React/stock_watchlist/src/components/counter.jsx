import {useState} from "react";
import style from './counter.module.css'


function Counter(){

    const [count, setCount] = useState(0);
    function handleAdd(){
        setCount(count+1)
    }

    function handleSubtract(){
        if (count > 0){
            setCount(count-1)}
    }

    function handleReset(){
        setCount(0)
    }

    return(
         <div className={style.counter}>
            <h2>Counter</h2>

            <h3>Count: {count}</h3>

            <button onClick={handleAdd}>Add </button>

            <button onClick={handleSubtract}>Subtract </button>

            <button onClick={handleReset}>Reset</button>
        </div>


    );

}

export default Counter;