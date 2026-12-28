import style from "./Modal.module.css";

function Modal({ title, children, onClose, onConfirm }) {
    return (
        <div className={style.modal_overlay}>
            <div className={style.modal_content}>
                <h2>{title}</h2>

                <div className={style.modal_body}>
                    {children}
                </div>

                <div className={style.modal_actions}>
                    <button onClick={onClose}>
                        Cancel
                    </button>

                    <button onClick={onConfirm}>
                        Confirm
                    </button>
                </div>
            </div>
        </div>
    );
}

export default Modal;