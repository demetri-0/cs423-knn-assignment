import marimo


__generated_with = "0.11.0"
app = marimo.App()


@app.cell
def _():
    import marimo as mo
    import pandas as pd
    from sklearn.model_selection import train_test_split

    bank = pd.read_csv("universal_bank.csv")

    return bank


@app.cell
def _(bank):
    bank.sample(5)


@app.cell
def _(bank):
    X = bank.drop(columns=["ID", "ZIP Code", "Personal Loan"])
    y = bank["Personal Loan"]

    X_train, X_holdout, y_train, y_holdout = train_test_split(
        X,
        y,
        test_size=0.4,
        random_state=42,
        stratify=y,
    )

    mo.md(
        f"""
        Loaded `{len(bank)}` customer records.

        Predictors exclude `ID` and `ZIP Code`. The target is `Personal Loan`.

        Data split:
        - Training: `{len(X_train)}` rows
        - Holdout: `{len(X_holdout)}` rows
        """
    )

    return X, X_holdout, X_train, bank, mo, pd, train_test_split, y, y_holdout, y_train


if __name__ == "__main__":
    app.run()
