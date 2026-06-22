import pandas as pd
from py2dcos.core.io.exporter import export_correlation_results


class DummyModel:
    def __init__(self):
        self.syncr = pd.DataFrame(
            [[1.0, 0.5], [0.5, 1.0]],
            index=[1000, 1001],
            columns=[1000, 1001],
        )
        self.asyncr = pd.DataFrame(
            [[0.0, -0.2], [0.2, 0.0]],
            index=[1000, 1001],
            columns=[1000, 1001],
        )


def test_export_correlation_results_creates_excel_file(tmp_path):
    model = DummyModel()
    output = tmp_path / "results.xlsx"

    export_correlation_results(model, output)

    assert output.exists()

    sheets = pd.read_excel(output, sheet_name=None, index_col=0)
    assert "Synchronous" in sheets
    assert "Asynchronous" in sheets
    assert sheets["Synchronous"].shape == model.syncr.shape
    assert sheets["Asynchronous"].shape == model.asyncr.shape