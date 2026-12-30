# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zustand._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zustand import _values as _storage
_linked_fn____npm_cache_packages_087394cbb9aede56c3_bbc6445e0b = False
def fn____npm_cache_packages_087394cbb9aede56c3_bbc6445e0b(state, local_t2p_l205_1523613f66_0, local_t2p_l206_5d7f623191_1, local_t2p_l207_f203ca8f52_2, local_t2p_l208_22c452a454_3, local_t2p_l209_724b6680cc_4, local_t2p_l210_0f00f135c2_5, local_t2p_l211_804722c2e7_6, local_t2p_l212_c44a312e45_7, local_t2p_l213_82c75efeee_8, local_t2p_l214_0cab2ba1c0_9, local_t2p_l215_d22d0faa12_10, local_t2p_l216_8c17a7d239_11, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_bbc6445e0b"
    if not _by_value:
        local_t2p_l205_1523613f66_0 = local_t2p_l205_1523613f66_0._value if not local_t2p_l205_1523613f66_0._state else local_t2p_l205_1523613f66_0.get()
        local_t2p_l206_5d7f623191_1 = local_t2p_l206_5d7f623191_1._value if not local_t2p_l206_5d7f623191_1._state else local_t2p_l206_5d7f623191_1.get()
        local_t2p_l207_f203ca8f52_2 = local_t2p_l207_f203ca8f52_2._value if not local_t2p_l207_f203ca8f52_2._state else local_t2p_l207_f203ca8f52_2.get()
        local_t2p_l208_22c452a454_3 = local_t2p_l208_22c452a454_3._value if not local_t2p_l208_22c452a454_3._state else local_t2p_l208_22c452a454_3.get()
        local_t2p_l209_724b6680cc_4 = local_t2p_l209_724b6680cc_4._value if not local_t2p_l209_724b6680cc_4._state else local_t2p_l209_724b6680cc_4.get()
        local_t2p_l210_0f00f135c2_5 = local_t2p_l210_0f00f135c2_5._value if not local_t2p_l210_0f00f135c2_5._state else local_t2p_l210_0f00f135c2_5.get()
        local_t2p_l211_804722c2e7_6 = local_t2p_l211_804722c2e7_6._value if not local_t2p_l211_804722c2e7_6._state else local_t2p_l211_804722c2e7_6.get()
        local_t2p_l212_c44a312e45_7 = local_t2p_l212_c44a312e45_7._value if not local_t2p_l212_c44a312e45_7._state else local_t2p_l212_c44a312e45_7.get()
        local_t2p_l213_82c75efeee_8 = local_t2p_l213_82c75efeee_8._value if not local_t2p_l213_82c75efeee_8._state else local_t2p_l213_82c75efeee_8.get()
        local_t2p_l214_0cab2ba1c0_9 = local_t2p_l214_0cab2ba1c0_9._value if not local_t2p_l214_0cab2ba1c0_9._state else local_t2p_l214_0cab2ba1c0_9.get()
        local_t2p_l216_8c17a7d239_11 = local_t2p_l216_8c17a7d239_11._value if not local_t2p_l216_8c17a7d239_11._state else local_t2p_l216_8c17a7d239_11.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_bbc6445e0b, unit_51912b912434, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_bbc6445e0b:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_d as unit_51912b912434
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_bbc6445e0b = True
    try:
        value_13 = local_t2p_l205_1523613f66_0
        value_14 = local_t2p_l206_5d7f623191_1
        value_15 = local_t2p_l207_f203ca8f52_2
        value_16 = local_t2p_l208_22c452a454_3
        value_17 = local_t2p_l209_724b6680cc_4
        value_18 = local_t2p_l210_0f00f135c2_5
        value_19 = local_t2p_l211_804722c2e7_6
        value_20 = local_t2p_l212_c44a312e45_7
        value_21 = local_t2p_l216_8c17a7d239_11
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l213_82c75efeee_8
        value_24 = _Cell(value_23)
        value_25 = local_t2p_l214_0cab2ba1c0_9
        value_26 = _Cell(value_25)
        value_27 = local_t2p_l216_8c17a7d239_11
        value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_27, 0.0, True)
        value_29 = local_t2p_l216_8c17a7d239_11
        value_30 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_29, 1.0, True)
        value_31 = local_t2p_l216_8c17a7d239_11
        value_32 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_31, 2.0, True)
        value_33 = unit_51912b912434.fn____npm_cache_packages_087394cbb9aede56c3_c8d405882a(state, value_13, value_14, value_15, value_16, value_17, value_18, value_19, value_20, value_22, value_24, value_26, value_28, value_30, value_32, True)
        return value_33
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_891fdbcccd = False
def fn____npm_cache_packages_087394cbb9aede56c3_891fdbcccd(state, local_t2p_l666_e16dd55cc3_0, local_t2p_l667_78a377b956_1, local_t2p_l668_105b601752_2, local_t2p_l669_b5eb9cb06d_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_891fdbcccd"
    if not _by_value:
        local_t2p_l666_e16dd55cc3_0 = local_t2p_l666_e16dd55cc3_0._value if not local_t2p_l666_e16dd55cc3_0._state else local_t2p_l666_e16dd55cc3_0.get()
        local_t2p_l667_78a377b956_1 = local_t2p_l667_78a377b956_1._value if not local_t2p_l667_78a377b956_1._state else local_t2p_l667_78a377b956_1.get()
        local_t2p_l669_b5eb9cb06d_3 = local_t2p_l669_b5eb9cb06d_3._value if not local_t2p_l669_b5eb9cb06d_3._state else local_t2p_l669_b5eb9cb06d_3.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_891fdbcccd, unit_51fda80c043a, unit_958813c7e5b7
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_891fdbcccd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_e as unit_958813c7e5b7
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_891fdbcccd = True
    try:
        value_5 = local_t2p_l669_b5eb9cb06d_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l666_e16dd55cc3_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l667_78a377b956_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l669_b5eb9cb06d_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l669_b5eb9cb06d_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_958813c7e5b7.fn____npm_cache_packages_087394cbb9aede56c3_40328bf507(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_9dfd1b3d3e = False
def fn____npm_cache_packages_087394cbb9aede56c3_9dfd1b3d3e(state, local_t2p_l1299_edf5fcfe9a_0, local_t2p_l1300_e1827f414e_1, local_t2p_l1301_92099740ff_2, local_t2p_l1302_fa0bc6be84_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_9dfd1b3d3e"
    if not _by_value:
        local_t2p_l1299_edf5fcfe9a_0 = local_t2p_l1299_edf5fcfe9a_0._value if not local_t2p_l1299_edf5fcfe9a_0._state else local_t2p_l1299_edf5fcfe9a_0.get()
        local_t2p_l1300_e1827f414e_1 = local_t2p_l1300_e1827f414e_1._value if not local_t2p_l1300_e1827f414e_1._state else local_t2p_l1300_e1827f414e_1.get()
        local_t2p_l1302_fa0bc6be84_3 = local_t2p_l1302_fa0bc6be84_3._value if not local_t2p_l1302_fa0bc6be84_3._state else local_t2p_l1302_fa0bc6be84_3.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_9dfd1b3d3e, unit_176a4f69985d, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_9dfd1b3d3e:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_1 as unit_176a4f69985d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_9dfd1b3d3e = True
    try:
        value_5 = local_t2p_l1302_fa0bc6be84_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1299_edf5fcfe9a_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1300_e1827f414e_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1302_fa0bc6be84_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1302_fa0bc6be84_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_176a4f69985d.fn____npm_cache_packages_087394cbb9aede56c3_0acb43c1de(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_0de0af61b4 = False
def fn____npm_cache_packages_087394cbb9aede56c3_0de0af61b4(state, local_t2p_l1310_3613d8cd44_0, local_t2p_l1311_97e8d11cca_1, local_t2p_l1312_27ee713011_2, local_t2p_l1313_2e9ecc8816_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_0de0af61b4"
    if not _by_value:
        local_t2p_l1310_3613d8cd44_0 = local_t2p_l1310_3613d8cd44_0._value if not local_t2p_l1310_3613d8cd44_0._state else local_t2p_l1310_3613d8cd44_0.get()
        local_t2p_l1311_97e8d11cca_1 = local_t2p_l1311_97e8d11cca_1._value if not local_t2p_l1311_97e8d11cca_1._state else local_t2p_l1311_97e8d11cca_1.get()
        local_t2p_l1313_2e9ecc8816_3 = local_t2p_l1313_2e9ecc8816_3._value if not local_t2p_l1313_2e9ecc8816_3._state else local_t2p_l1313_2e9ecc8816_3.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_0de0af61b4, unit_5e1635a7b8e7
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_0de0af61b4:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_6 as unit_5e1635a7b8e7
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_0de0af61b4 = True
    try:
        value_5 = local_t2p_l1313_2e9ecc8816_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1310_3613d8cd44_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1311_97e8d11cca_1
        value_10 = _Cell(value_9)
        value_11 = unit_5e1635a7b8e7.fn____npm_cache_packages_087394cbb9aede56c3_c2107c2683(state, value_6, value_8, value_10)
        return value_11
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_bc96eb8628 = False
def fn____npm_cache_packages_087394cbb9aede56c3_bc96eb8628(state, local_t2p_l1412_ae748a23bd_0, local_t2p_l1413_db7f8324f5_1, local_t2p_l1414_bb53569d08_2, local_t2p_l1415_7f79b0c548_3, local_t2p_l1416_b1b9360b0e_4, local_t2p_l1417_99a0287a9e_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_bc96eb8628"
    if not _by_value:
        local_t2p_l1412_ae748a23bd_0 = local_t2p_l1412_ae748a23bd_0._value if not local_t2p_l1412_ae748a23bd_0._state else local_t2p_l1412_ae748a23bd_0.get()
        local_t2p_l1413_db7f8324f5_1 = local_t2p_l1413_db7f8324f5_1._value if not local_t2p_l1413_db7f8324f5_1._state else local_t2p_l1413_db7f8324f5_1.get()
        local_t2p_l1417_99a0287a9e_5 = local_t2p_l1417_99a0287a9e_5._value if not local_t2p_l1417_99a0287a9e_5._state else local_t2p_l1417_99a0287a9e_5.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_bc96eb8628, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_bc96eb8628:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_bc96eb8628 = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_a2", True, True)
        local_t2p_l1418_902e7ed3e9_7 = value_7
        value_9 = local_t2p_l1418_902e7ed3e9_7
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_10, True)
        value_12 = local_t2p_l1417_99a0287a9e_5
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_14 = local_t2p_l1412_ae748a23bd_0
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_16 = _Vector([], 0)
        local_t2p_l1419_3bca362783_16 = _Cell(value_16)
        value_18 = local_t2p_l1419_3bca362783_16
        value_19 = value_18
        value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_14, value_15, value_19, "get", True, True)
        local_t2p_l1420_5cc24457d0_20 = value_20
        value_22 = local_t2p_l1418_902e7ed3e9_7
        value_23 = local_t2p_l1420_5cc24457d0_20
        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_22, value_23, True)
        value_25 = local_t2p_l1420_5cc24457d0_20
        value_26 = value_25
        value_27 = value_26
        value_28 = _Cell(value_27)
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
        value_30 = _Cell(value_29)
        value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsLooseEqual_118140____381cfa57de(state, value_28, value_30)
        value_32 = not (value_31)
        value_33 = value_32
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_33,))
        value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_34, True)
        if value_35:
            value_37 = local_t2p_l1418_902e7ed3e9_7
            value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_37, True)
            value_36 = value_38
        else:
            value_39 = local_t2p_l1413_db7f8324f5_1
            value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_39, True)
            value_36 = value_40
        value_41 = _Cell(value_36)
        value_42 = _Vector([value_41], 1)
        local_t2p_l1421_7a7f85c6ff_42 = _Cell(value_42)
        value_44 = local_t2p_l1421_7a7f85c6ff_42
        value_45 = value_44
        value_46 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_12, value_13, value_45, "cb", True, True)
        return value_46
        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_47
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_4dc2c69379 = False
def fn____npm_cache_packages_087394cbb9aede56c3_4dc2c69379(state, local_t2p_l1481_4fb054f1df_0, local_t2p_l1482_aa6db7a8dd_1, local_t2p_l1483_6c868bb847_2, local_t2p_l1484_3f2dd37de8_3, local_t2p_l1485_573a8904c7_4, local_t2p_l1486_be99b795f5_5, local_t2p_l1487_b1015d86fd_6, local_t2p_l1488_22110936e9_7, local_t2p_l1489_0387b22330_8, local_t2p_l1490_39ba8a5477_9, _by_value=False):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_4dc2c69379"
    if not _by_value:
        local_t2p_l1481_4fb054f1df_0 = local_t2p_l1481_4fb054f1df_0._value if not local_t2p_l1481_4fb054f1df_0._state else local_t2p_l1481_4fb054f1df_0.get()
        local_t2p_l1482_aa6db7a8dd_1 = local_t2p_l1482_aa6db7a8dd_1._value if not local_t2p_l1482_aa6db7a8dd_1._state else local_t2p_l1482_aa6db7a8dd_1.get()
        local_t2p_l1483_6c868bb847_2 = local_t2p_l1483_6c868bb847_2._value if not local_t2p_l1483_6c868bb847_2._state else local_t2p_l1483_6c868bb847_2.get()
        local_t2p_l1484_3f2dd37de8_3 = local_t2p_l1484_3f2dd37de8_3._value if not local_t2p_l1484_3f2dd37de8_3._state else local_t2p_l1484_3f2dd37de8_3.get()
        local_t2p_l1485_573a8904c7_4 = local_t2p_l1485_573a8904c7_4._value if not local_t2p_l1485_573a8904c7_4._state else local_t2p_l1485_573a8904c7_4.get()
        local_t2p_l1486_be99b795f5_5 = local_t2p_l1486_be99b795f5_5._value if not local_t2p_l1486_be99b795f5_5._state else local_t2p_l1486_be99b795f5_5.get()
        local_t2p_l1487_b1015d86fd_6 = local_t2p_l1487_b1015d86fd_6._value if not local_t2p_l1487_b1015d86fd_6._state else local_t2p_l1487_b1015d86fd_6.get()
        local_t2p_l1488_22110936e9_7 = local_t2p_l1488_22110936e9_7._value if not local_t2p_l1488_22110936e9_7._state else local_t2p_l1488_22110936e9_7.get()
        local_t2p_l1490_39ba8a5477_9 = local_t2p_l1490_39ba8a5477_9._value if not local_t2p_l1490_39ba8a5477_9._state else local_t2p_l1490_39ba8a5477_9.get()
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_4dc2c69379, unit_51fda80c043a, unit_d6ab9f6c6ccb
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_4dc2c69379:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_0 as unit_d6ab9f6c6ccb
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_4dc2c69379 = True
    try:
        value_11 = local_t2p_l1481_4fb054f1df_0
        value_12 = local_t2p_l1482_aa6db7a8dd_1
        value_13 = local_t2p_l1483_6c868bb847_2
        value_14 = local_t2p_l1484_3f2dd37de8_3
        value_15 = local_t2p_l1485_573a8904c7_4
        value_16 = local_t2p_l1486_be99b795f5_5
        value_17 = local_t2p_l1490_39ba8a5477_9
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l1487_b1015d86fd_6
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l1488_22110936e9_7
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l1490_39ba8a5477_9
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_23, 0.0, True)
        value_25 = unit_d6ab9f6c6ccb.fn____npm_cache_packages_087394cbb9aede56c3_725bc8cc4d(state, value_11, value_12, value_13, value_14, value_15, value_16, value_18, value_20, value_22, value_24, True)
        return value_25
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_01c773223f = False
def fn____npm_cache_packages_087394cbb9aede56c3_01c773223f(state):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_01c773223f"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_01c773223f, unit_cd8f1bf3f4c0
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_01c773223f:
        from pcc_npm_zustand.units.esm import middleware_67fc01ce6f as unit_cd8f1bf3f4c0
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_01c773223f = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_087394cbb9aede56c3_ccb792ed08
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_087394cbb9aede56c3_fd14d91851 = False
def fn____npm_cache_packages_087394cbb9aede56c3_fd14d91851(state):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_fd14d91851"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_fd14d91851, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_fd14d91851:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_fd14d91851 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "devtoolsImpl", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
