import pytest
import fullstack.daycut as mod

CASES = [
    ("dct_local_day", (1,)),
    ("dct_cross_day_event", (1,)),
    ("dct_poll_compensate", (1,)),
    ("dct_group_recalc", (1,)),
    ("dct_merge_request", (1,)),
    ("dct_version_align", (1,)),
    ("load_daycut", (1,)),
    ("build_daycut", (1,)),
    ("render_daycut", (1,)),
    ("validate_daycut", (1,)),
    ("metrics_daycut", (1,)),
    ("audit_daycut", (1,)),
    ("fallback_daycut", (1,)),
    ("determinism_daycut", (1,)),
    ("replay_daycut", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
