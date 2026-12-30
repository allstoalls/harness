# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_f5e57a501c = False
def fn____npm_cache_packages_e149b34141797f1bdf_f5e57a501c(state, local_t2p_l282_eccd916f33_0, local_t2p_l283_a60f7df81f_1, local_t2p_l284_dfa7d30a39_2, local_t2p_l285_2425caa580_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f5e57a501c"
    if not _by_value:
        local_t2p_l282_eccd916f33_0 = local_t2p_l282_eccd916f33_0._value if not local_t2p_l282_eccd916f33_0._state else local_t2p_l282_eccd916f33_0.get()
        local_t2p_l283_a60f7df81f_1 = local_t2p_l283_a60f7df81f_1._value if not local_t2p_l283_a60f7df81f_1._state else local_t2p_l283_a60f7df81f_1.get()
        local_t2p_l285_2425caa580_3 = local_t2p_l285_2425caa580_3._value if not local_t2p_l285_2425caa580_3._state else local_t2p_l285_2425caa580_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f5e57a501c, unit_51fda80c043a, unit_58e64ad79ed1
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f5e57a501c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_5 as unit_58e64ad79ed1
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f5e57a501c = True
    try:
        value_5 = local_t2p_l285_2425caa580_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l282_eccd916f33_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l283_a60f7df81f_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l285_2425caa580_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_58e64ad79ed1.fn____npm_cache_packages_e149b34141797f1bdf_b4b92bd7af(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a5ec0fb55b = False
def fn____npm_cache_packages_e149b34141797f1bdf_a5ec0fb55b(state, local_t2p_l414_2e85eb511f_0, local_t2p_l415_301f0c8f2d_1, local_t2p_l416_80449e707c_2, local_t2p_l417_d86c330bbb_3, local_t2p_l418_86f5d81ddc_4, local_t2p_l419_2e543eb58d_5, local_t2p_l420_2323411c5e_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a5ec0fb55b"
    if not _by_value:
        local_t2p_l414_2e85eb511f_0 = local_t2p_l414_2e85eb511f_0._value if not local_t2p_l414_2e85eb511f_0._state else local_t2p_l414_2e85eb511f_0.get()
        local_t2p_l415_301f0c8f2d_1 = local_t2p_l415_301f0c8f2d_1._value if not local_t2p_l415_301f0c8f2d_1._state else local_t2p_l415_301f0c8f2d_1.get()
        local_t2p_l416_80449e707c_2 = local_t2p_l416_80449e707c_2._value if not local_t2p_l416_80449e707c_2._state else local_t2p_l416_80449e707c_2.get()
        local_t2p_l417_d86c330bbb_3 = local_t2p_l417_d86c330bbb_3._value if not local_t2p_l417_d86c330bbb_3._state else local_t2p_l417_d86c330bbb_3.get()
        local_t2p_l418_86f5d81ddc_4 = local_t2p_l418_86f5d81ddc_4._value if not local_t2p_l418_86f5d81ddc_4._state else local_t2p_l418_86f5d81ddc_4.get()
        local_t2p_l420_2323411c5e_6 = local_t2p_l420_2323411c5e_6._value if not local_t2p_l420_2323411c5e_6._state else local_t2p_l420_2323411c5e_6.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a5ec0fb55b, unit_50c551cad8c1, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a5ec0fb55b:
        from pcc_npm_zod.units.v4.core.errors_9b5c07b2a9.functions import part_f as unit_50c551cad8c1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a5ec0fb55b = True
    try:
        value_8 = local_t2p_l414_2e85eb511f_0
        value_9 = local_t2p_l415_301f0c8f2d_1
        value_10 = local_t2p_l416_80449e707c_2
        value_11 = local_t2p_l420_2323411c5e_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l417_d86c330bbb_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l418_86f5d81ddc_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l420_2323411c5e_6
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = unit_50c551cad8c1.fn____npm_cache_packages_e149b34141797f1bdf_3c4bfcba08(state, value_8, value_9, value_10, value_12, value_14, value_16, value_18, True)
        return value_19
        return None
    except _Return as returned:
        return returned.value
