import numpy as np
from scipy.stats import chi2_contingency


class ChiSquareDetector:

    def calculate(self, reference, current, bins=10):

        reference = reference.dropna()
        current = current.dropna()

        breakpoints = np.linspace(
            min(reference.min(), current.min()),
            max(reference.max(), current.max()),
            bins + 1
        )

        reference_freq, _ = np.histogram(reference, bins=breakpoints)
        current_freq, _ = np.histogram(current, bins=breakpoints)

        # Add 1 to every bin to avoid zero frequencies
        reference_freq = reference_freq + 1
        current_freq = current_freq + 1

        contingency_table = np.array([
            reference_freq,
            current_freq
        ])

        chi2, p_value, _, _ = chi2_contingency(contingency_table)

        return (
            round(float(chi2), 4),
            round(float(p_value), 4)
        )