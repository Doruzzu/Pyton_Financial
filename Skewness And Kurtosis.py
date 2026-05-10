import pandas as pd
import os

os.chdir(r"C:\Users\Doru\Desktop\port")

def get_hfi_returns():
    """
    Loads and formats the EDHEC Hedge Fund Indices dataset.

    The function:
    - Reads the CSV file containing hedge fund index returns
    - Uses the first column as the date index
    - Converts the index to monthly periods
    - Converts percentage returns into decimal format

    Returns
    -------
    pandas.DataFrame
        DataFrame containing monthly hedge fund index returns.
    """

    data = pd.read_csv(
        "edhec-hedgefundindices.csv",
        header=0,
        index_col=0,
        parse_dates=True
    )

    data.index = pd.to_datetime(data.index).to_period('M')
    data = data / 100

    return data


def skewness(returns):
    """
    Computes the skewness of a return series or DataFrame.

    Skewness measures the asymmetry of a distribution:
    - Positive skewness indicates a longer right tail
    - Negative skewness indicates a longer left tail
    - A skewness close to zero suggests a symmetric distribution

    Parameters
    ----------
    returns : pandas.Series or pandas.DataFrame
        Asset returns.

    Returns
    -------
    float or pandas.Series
        Skewness value(s) of the distribution.
    """

    mean_returns = returns.mean()
    numerator = ((returns - mean_returns) ** 3).mean()
    denominator = returns.std(ddof=0)

    return numerator / denominator**3


def kurtosis(returns):
    """
    Computes the kurtosis of a return series or DataFrame.

    Kurtosis measures the heaviness of the tails of a distribution:
    - High kurtosis indicates more extreme observations (fat tails)
    - Low kurtosis indicates fewer extreme values
    - A normal distribution has kurtosis close to 3

    Parameters
    ----------
    returns : pandas.Series or pandas.DataFrame
        Asset returns.

    Returns
    -------
    float or pandas.Series
        Kurtosis value(s) of the distribution.
    """

    mean_returns = returns.mean()
    numerator = ((returns - mean_returns) ** 4).mean()
    denominator = returns.std(ddof=0)

    return numerator / denominator**4

hedge_rets=get_hfi_returns()

print(kurtosis(hedge_rets))
