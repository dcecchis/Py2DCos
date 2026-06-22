from __future__ import annotations

from pathlib import Path
import pandas as pd
from py2dcos.core.math.correlation_model import CorrelationModel


def export_correlation_results(model: CorrelationModel, path: str | Path) -> None:
    """
    Export computed 2D correlation matrices to an Excel workbook.

    The exported file contains two sheets:
    - Synchronous
    - Asynchronous
    """
    output_path = Path(path)

    with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
        model.syncr.to_excel(writer, sheet_name="Synchronous")
        model.asyncr.to_excel(writer, sheet_name="Asynchronous")