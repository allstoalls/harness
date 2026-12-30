# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1960_d899ff6f48 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1960_d899ff6f48(state, local_t2p_l126_a538c967b7_0, local_t2p_l127_ca7e0756c7_1, local_t2p_l128_3a025aedb1_2, local_t2p_l129_56603719a4_3, local_t2p_l130_57da4bd172_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1960_d899ff6f48"
    if not _by_value:
        local_t2p_l126_a538c967b7_0 = local_t2p_l126_a538c967b7_0._value if not local_t2p_l126_a538c967b7_0._state else local_t2p_l126_a538c967b7_0.get()
        local_t2p_l127_ca7e0756c7_1 = local_t2p_l127_ca7e0756c7_1._value if not local_t2p_l127_ca7e0756c7_1._state else local_t2p_l127_ca7e0756c7_1.get()
        local_t2p_l128_3a025aedb1_2 = local_t2p_l128_3a025aedb1_2._value if not local_t2p_l128_3a025aedb1_2._state else local_t2p_l128_3a025aedb1_2.get()
        local_t2p_l130_57da4bd172_4 = local_t2p_l130_57da4bd172_4._value if not local_t2p_l130_57da4bd172_4._state else local_t2p_l130_57da4bd172_4.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1960_d899ff6f48, unit_51fda80c043a, unit_f12dc68dab1e
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1960_d899ff6f48:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_7 as unit_f12dc68dab1e
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1960_d899ff6f48 = True
    try:
        value_6 = local_t2p_l126_a538c967b7_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l130_57da4bd172_4
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l127_ca7e0756c7_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l128_3a025aedb1_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l130_57da4bd172_4
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 0.0, True)
        value_16 = unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_fn_1960___f5b5586f9e(state, value_7, value_9, value_11, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_ctor_6331_34ebf14287 = False
def fn_vendor_cordis_src_fiber_ts_t2p_ctor_6331_34ebf14287(state, local_t2p_l229_5aaa784563_0, local_t2p_l230_8e22a7c75d_1, local_t2p_l231_a364d5672e_2, local_t2p_l232_30d45adcf1_3, local_t2p_l233_e0ea624ee3_4, local_t2p_l234_99f8724dff_5, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_ctor_6331_34ebf14287"
    if not _by_value:
        local_t2p_l229_5aaa784563_0 = local_t2p_l229_5aaa784563_0._value if not local_t2p_l229_5aaa784563_0._state else local_t2p_l229_5aaa784563_0.get()
        local_t2p_l230_8e22a7c75d_1 = local_t2p_l230_8e22a7c75d_1._value if not local_t2p_l230_8e22a7c75d_1._state else local_t2p_l230_8e22a7c75d_1.get()
        local_t2p_l231_a364d5672e_2 = local_t2p_l231_a364d5672e_2._value if not local_t2p_l231_a364d5672e_2._state else local_t2p_l231_a364d5672e_2.get()
        local_t2p_l232_30d45adcf1_3 = local_t2p_l232_30d45adcf1_3._value if not local_t2p_l232_30d45adcf1_3._state else local_t2p_l232_30d45adcf1_3.get()
        local_t2p_l233_e0ea624ee3_4 = local_t2p_l233_e0ea624ee3_4._value if not local_t2p_l233_e0ea624ee3_4._state else local_t2p_l233_e0ea624ee3_4.get()
        local_t2p_l234_99f8724dff_5 = local_t2p_l234_99f8724dff_5._value if not local_t2p_l234_99f8724dff_5._state else local_t2p_l234_99f8724dff_5.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_ctor_6331_34ebf14287, unit_3d0c4d3b503e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_ctor_6331_34ebf14287:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_ctor_6331_34ebf14287 = True
    try:
        value_7 = local_t2p_l233_e0ea624ee3_4
        local_t2p_l235_26c22d455c_7 = value_7
        value_9 = local_t2p_l235_26c22d455c_7
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_11 = _storage._equal_e18b50ad06c684(value_9, value_10)
        if value_11:
            value_13 = local_t2p_l229_5aaa784563_0
            value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_13, "FiberError", True)
            value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_14, "messages", True)
            value_16 = local_t2p_l232_30d45adcf1_3
            value_17 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_15, value_16, True)
            value_12 = value_17
        else:
            value_18 = local_t2p_l235_26c22d455c_7
            value_12 = value_18
        value_19 = value_12
        local_t2p_l236_fe30b3e5b5_19 = value_19
        value_21 = local_t2p_l231_a364d5672e_2
        value_22 = local_t2p_l230_8e22a7c75d_1
        value_23 = local_t2p_l236_fe30b3e5b5_19
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_24], 1)
        local_t2p_l237_c486ecb3d7_25 = _Cell(value_25)
        value_27 = local_t2p_l237_c486ecb3d7_25
        value_28 = value_27
        value_29 = local_t2p_l234_99f8724dff_5
        value_30 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSuperConstructAt_97217__7f39e07d0e(state, value_21, value_22, value_28, value_29, True)
        value_31 = local_t2p_l230_8e22a7c75d_1
        value_32 = local_t2p_l232_30d45adcf1_3
        value_33 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSet_44749____416c63e2ff(state, value_31, "code", value_32, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_13_bfa948ec3d = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_13_bfa948ec3d(state, local_t2p_l268_7121389634_0, local_t2p_l269_2fffba3d24_1, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_13_bfa948ec3d"
    if not _by_value:
        local_t2p_l269_2fffba3d24_1 = local_t2p_l269_2fffba3d24_1._value if not local_t2p_l269_2fffba3d24_1._state else local_t2p_l269_2fffba3d24_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_13_bfa948ec3d, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_13_bfa948ec3d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_13_bfa948ec3d = True
    try:
        value_3 = local_t2p_l269_2fffba3d24_1
        value_4 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_3, "_disposed", True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_4, True)
        if value_5:
            value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
            value_6 = value_7
        else:
            value_8 = local_t2p_l269_2fffba3d24_1
            value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "id", True)
            value_6 = value_9
        return value_6
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_10
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1870_edd168017c = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1870_edd168017c(state, local_t2p_l694_4663863b8a_0, local_t2p_l695_c036deef79_1, local_t2p_l696_cdc11a75b6_2, local_t2p_l697_7c5a81d2ed_3, local_t2p_l698_842daee19c_4, local_t2p_l699_7be156771c_5, local_t2p_l700_7aaa304b72_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1870_edd168017c"
    if not _by_value:
        local_t2p_l694_4663863b8a_0 = local_t2p_l694_4663863b8a_0._value if not local_t2p_l694_4663863b8a_0._state else local_t2p_l694_4663863b8a_0.get()
        local_t2p_l695_c036deef79_1 = local_t2p_l695_c036deef79_1._value if not local_t2p_l695_c036deef79_1._state else local_t2p_l695_c036deef79_1.get()
        local_t2p_l696_cdc11a75b6_2 = local_t2p_l696_cdc11a75b6_2._value if not local_t2p_l696_cdc11a75b6_2._state else local_t2p_l696_cdc11a75b6_2.get()
        local_t2p_l697_7c5a81d2ed_3 = local_t2p_l697_7c5a81d2ed_3._value if not local_t2p_l697_7c5a81d2ed_3._state else local_t2p_l697_7c5a81d2ed_3.get()
        local_t2p_l698_842daee19c_4 = local_t2p_l698_842daee19c_4._value if not local_t2p_l698_842daee19c_4._state else local_t2p_l698_842daee19c_4.get()
        local_t2p_l700_7aaa304b72_6 = local_t2p_l700_7aaa304b72_6._value if not local_t2p_l700_7aaa304b72_6._state else local_t2p_l700_7aaa304b72_6.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1870_edd168017c, unit_514c3ba0a3be, unit_51fda80c043a
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1870_edd168017c:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_8 as unit_514c3ba0a3be
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1870_edd168017c = True
    try:
        value_8 = local_t2p_l694_4663863b8a_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l695_c036deef79_1
        value_11 = local_t2p_l696_cdc11a75b6_2
        value_12 = local_t2p_l700_7aaa304b72_6
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l697_7c5a81d2ed_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l698_842daee19c_4
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l700_7aaa304b72_6
        value_19 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_18, 0.0, True)
        value_20 = local_t2p_l700_7aaa304b72_6
        value_21 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_20, 1.0, True)
        value_22 = unit_514c3ba0a3be.fn_vendor_cordis_src_fiber_ts_t2p_fn_18701__098ef43127(state, value_9, value_10, value_11, value_13, value_15, value_17, value_19, value_21, True)
        return value_22
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1938_3a7c64bdc0 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_1938_3a7c64bdc0(state, local_t2p_l791_77a3dcc44d_0, local_t2p_l792_e80decd9ae_1, local_t2p_l793_344a959441_2, local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_1938_3a7c64bdc0"
    if not _by_value:
        local_t2p_l791_77a3dcc44d_0 = local_t2p_l791_77a3dcc44d_0._value if not local_t2p_l791_77a3dcc44d_0._state else local_t2p_l791_77a3dcc44d_0.get()
        local_t2p_l792_e80decd9ae_1 = local_t2p_l792_e80decd9ae_1._value if not local_t2p_l792_e80decd9ae_1._state else local_t2p_l792_e80decd9ae_1.get()
        local_t2p_l793_344a959441_2 = local_t2p_l793_344a959441_2._value if not local_t2p_l793_344a959441_2._state else local_t2p_l793_344a959441_2.get()
        local_t2p_l794_27b0d47a26_3 = local_t2p_l794_27b0d47a26_3._value if not local_t2p_l794_27b0d47a26_3._state else local_t2p_l794_27b0d47a26_3.get()
        local_t2p_l795_04ea3e215e_4 = local_t2p_l795_04ea3e215e_4._value if not local_t2p_l795_04ea3e215e_4._state else local_t2p_l795_04ea3e215e_4.get()
        local_t2p_l796_5bc983b448_5 = local_t2p_l796_5bc983b448_5._value if not local_t2p_l796_5bc983b448_5._state else local_t2p_l796_5bc983b448_5.get()
        local_t2p_l798_4cfe301086_7 = local_t2p_l798_4cfe301086_7._value if not local_t2p_l798_4cfe301086_7._state else local_t2p_l798_4cfe301086_7.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1938_3a7c64bdc0, unit_2f3b6f3333d2
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1938_3a7c64bdc0:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_2 as unit_2f3b6f3333d2
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_1938_3a7c64bdc0 = True
    try:
        value_9 = local_t2p_l791_77a3dcc44d_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l792_e80decd9ae_1
        value_12 = local_t2p_l793_344a959441_2
        value_13 = local_t2p_l794_27b0d47a26_3
        value_14 = local_t2p_l798_4cfe301086_7
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l795_04ea3e215e_4
        value_17 = _Cell(value_16)
        value_18 = local_t2p_l796_5bc983b448_5
        value_19 = _Cell(value_18)
        value_20 = unit_2f3b6f3333d2.fn_vendor_cordis_src_fiber_ts_t2p_fn_19387__7440126226(state, value_10, value_11, value_12, value_13, value_15, value_17, value_19, True)
        return value_20
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_19082__467543d4fa = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_19082__467543d4fa(state, local_t2p_l799_63244c57b8_0, local_t2p_l800_01416cdfca_1, local_t2p_l801_04995216b3_2, local_t2p_l802_ff0ab0d4d6_3, local_t2p_l803_d977491218_4, local_t2p_l804_35ac0914a3_5, local_t2p_l805_7b21692dbc_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_19082__467543d4fa"
    if not _by_value:
        local_t2p_l799_63244c57b8_0 = local_t2p_l799_63244c57b8_0._value if not local_t2p_l799_63244c57b8_0._state else local_t2p_l799_63244c57b8_0.get()
        local_t2p_l800_01416cdfca_1 = local_t2p_l800_01416cdfca_1._value if not local_t2p_l800_01416cdfca_1._state else local_t2p_l800_01416cdfca_1.get()
        local_t2p_l801_04995216b3_2 = local_t2p_l801_04995216b3_2._value if not local_t2p_l801_04995216b3_2._state else local_t2p_l801_04995216b3_2.get()
        local_t2p_l805_7b21692dbc_6 = local_t2p_l805_7b21692dbc_6._value if not local_t2p_l805_7b21692dbc_6._state else local_t2p_l805_7b21692dbc_6.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_19082__467543d4fa, unit_51fda80c043a, unit_5b13a77dc822, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_de618a50001c, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_19082__467543d4fa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_19082__467543d4fa = True
    try:
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "result", True, True)
        local_t2p_l806_16615175a1_8 = value_8
        value_10 = local_t2p_l806_16615175a1_8
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_11, True)
        value_13 = None
        try:
            try:
                value_15 = local_t2p_l805_7b21692dbc_6
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                def value_17():
                    nonlocal local_t2p_l799_63244c57b8_0, local_t2p_l800_01416cdfca_1, local_t2p_l801_04995216b3_2, local_t2p_l805_7b21692dbc_6
                    value_18 = _Vector([], 0)
                    local_t2p_l807_11a7516021_18 = _Cell(value_18)
                    value_20 = local_t2p_l807_11a7516021_18
                    value_21 = value_20
                    return value_21
                value_22 = value_17()
                value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_15, value_16, value_22, "callback", True, True)
                local_t2p_l808_fcfd6368a8_23 = value_23
                value_25 = local_t2p_l806_16615175a1_8
                value_26 = local_t2p_l808_fcfd6368a8_23
                value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_25, value_26, True)
                value_28 = local_t2p_l808_fcfd6368a8_23
                value_29 = value_28
                value_30 = value_29
            except _Thrown as value_14:
                if value_14.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l809_89e6ac0d34_30 = _Cell(value_14.value)
                    value_32 = local_t2p_l801_04995216b3_2
                    value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_32, True)
                    value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_35 = _Vector([], 0)
                    local_t2p_l810_81e3dd0f30_35 = _Cell(value_35)
                    value_37 = local_t2p_l810_81e3dd0f30_35
                    value_38 = value_37
                    value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_33, value_34, value_38, "removeWrapper", True, True)
                    value_40 = local_t2p_l809_89e6ac0d34_30._value if not local_t2p_l809_89e6ac0d34_30._state else local_t2p_l809_89e6ac0d34_30.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_40, True)
                else:
                    raise
        except BaseException as value_14:
            value_13 = value_14
        if not isinstance(value_13, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_13):
                    pass
            except BaseException as value_14:
                value_13 = value_14
        if value_13 is not None:
            raise value_13
        value_41 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f
        value_41 = value_41._value if not value_41._state else value_41.get()
        value_42 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_41, "isObject", "isObject", True)
        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_44 = local_t2p_l806_16615175a1_8
        value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_44, True)
        value_46 = _Cell(value_45)
        value_47 = _Vector([value_46], 1)
        local_t2p_l811_dbc73851c1_47 = _Cell(value_47)
        value_49 = local_t2p_l811_dbc73851c1_47
        value_50 = value_49
        value_51 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_42, value_43, value_50, "isObject", True, True)
        local_t2p_l812_8be75d12a9_51 = value_51
        value_53 = local_t2p_l812_8be75d12a9_51
        value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_53, True)
        if value_54:
            value_56 = local_t2p_l806_16615175a1_8
            value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_56, True)
            value_58 = "then"
            value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_58,))
            value_60 = unit_de618a50001c.fn_t2p_rt_core_ts_jsIn_399149____b5af548a2d(state, value_57, value_59, True)
            value_61 = value_60
            value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_61,))
            value_55 = value_62
        else:
            value_63 = local_t2p_l812_8be75d12a9_51
            value_55 = value_63
        value_64 = value_55
        value_65 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_64, True)
        if value_65:
            value_66 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "pending", False, True)
            local_t2p_l813_c80be2be52_66 = value_66
            value_68 = local_t2p_l813_c80be2be52_66
            value_69 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Promise", True, True)
            local_t2p_l814_96e50a172b_69 = value_69
            value_71 = local_t2p_l814_96e50a172b_69
            value_72 = "resolve"
            value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_72,))
            value_74 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_71, value_73, True)
            local_t2p_l815_2b5c5f8886_74 = value_74
            value_76 = local_t2p_l814_96e50a172b_69
            value_77 = local_t2p_l815_2b5c5f8886_74
            value_78 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_76, value_77, True)
            local_t2p_l816_7a38bb7514_78 = value_78
            value_80 = local_t2p_l816_7a38bb7514_78
            value_81 = local_t2p_l814_96e50a172b_69
            value_82 = local_t2p_l815_2b5c5f8886_74
            def value_83():
                nonlocal local_t2p_l799_63244c57b8_0, local_t2p_l800_01416cdfca_1, local_t2p_l801_04995216b3_2, local_t2p_l805_7b21692dbc_6
                value_84 = local_t2p_l806_16615175a1_8
                value_85 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_84, True)
                value_86 = _Cell(value_85)
                value_87 = _Vector([value_86], 1)
                local_t2p_l817_3c945fe32a_87 = _Cell(value_87)
                value_89 = local_t2p_l817_3c945fe32a_87
                value_90 = value_89
                return value_90
            value_91 = value_83()
            value_92 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_80, value_81, value_82, value_91, True)
            value_93 = value_92
            local_t2p_l818_9c61db4393_93 = value_93
            value_95 = local_t2p_l818_9c61db4393_93
            value_96 = "finally"
            value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_96,))
            value_98 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_95, value_97, True)
            local_t2p_l819_ac1b72ef0e_98 = value_98
            value_100 = local_t2p_l818_9c61db4393_93
            value_101 = local_t2p_l819_ac1b72ef0e_98
            value_102 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_100, value_101, True)
            local_t2p_l820_155c17c366_102 = value_102
            value_104 = local_t2p_l820_155c17c366_102
            value_105 = local_t2p_l818_9c61db4393_93
            value_106 = local_t2p_l819_ac1b72ef0e_98
            value_107 = local_t2p_l799_63244c57b8_0
            value_108 = _Cell(value_107)
            value_109 = local_t2p_l800_01416cdfca_1
            value_110 = _Cell(value_109)
            value_111 = local_t2p_l801_04995216b3_2
            value_112 = _Cell(value_111)
            value_113 = local_t2p_l813_c80be2be52_66
            value_114 = _Cell(value_113)
            def value_115(capture0, capture1, capture2, capture3):
                def invoke(argument4, argument5, argument6, argument7):
                    return fn_vendor_cordis_src_fiber_ts_t2p_call_1938_3a7c64bdc0(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                def clone():
                    value_116 = capture0._value if not capture0._state else capture0.get()
                    value_117 = _Cell(value_116)
                    value_118 = capture1._value if not capture1._state else capture1.get()
                    value_119 = _Cell(value_118)
                    value_120 = capture2._value if not capture2._state else capture2.get()
                    value_121 = _Cell(value_120)
                    value_122 = capture3._value if not capture3._state else capture3.get()
                    value_123 = _Cell(value_122)
                    return value_115(value_117, value_119, value_121, value_123)
                return _Function(fn_vendor_cordis_src_fiber_ts_t2p_call_1938_3a7c64bdc0, invoke, clone, state._function_code(fn_vendor_cordis_src_fiber_ts_t2p_call_1938_3a7c64bdc0), (state, capture0, capture1, capture2, capture3,))
            value_124 = value_115(value_108, value_110, value_112, value_114)
            value_125 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_124, True)
            value_126 = _Cell(value_125)
            value_127 = _Vector([value_126], 1)
            local_t2p_l821_1fd1a58e33_127 = _Cell(value_127)
            value_129 = local_t2p_l821_1fd1a58e33_127
            value_130 = value_129
            value_131 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_104, value_105, value_106, value_130, True)
            value_132 = value_131
            value_133 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_68, value_132, True)
            value_134 = local_t2p_l813_c80be2be52_66
            value_135 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_134, True)
            local_t2p_l822_2e65f76d5d_135 = value_135
            value_137 = local_t2p_l800_01416cdfca_1
            value_138 = local_t2p_l822_2e65f76d5d_135
            value_139 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_137, value_138, True)
            value_140 = local_t2p_l822_2e65f76d5d_135
            value_141 = value_140
            value_142 = value_141
            raise _Return(value_142)
        else:
            pass
        value_143 = local_t2p_l801_04995216b3_2
        value_144 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_143, True)
        value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_146 = _Vector([], 0)
        local_t2p_l823_f61a35aebc_146 = _Cell(value_146)
        value_148 = local_t2p_l823_f61a35aebc_146
        value_149 = value_148
        value_150 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_144, value_145, value_149, "removeWrapper", True, True)
        value_151 = local_t2p_l806_16615175a1_8
        value_152 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_151, True)
        raise _Return(value_152)
        value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_153)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_214_882fa7d3f1 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_214_882fa7d3f1(state, local_t2p_l964_7a71a6f838_0, local_t2p_l965_1be1a4cd78_1, local_t2p_l966_8e3c83d514_2, local_t2p_l967_d5ebaad8cd_3, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_214_882fa7d3f1"
    if not _by_value:
        local_t2p_l967_d5ebaad8cd_3 = local_t2p_l967_d5ebaad8cd_3._value if not local_t2p_l967_d5ebaad8cd_3._state else local_t2p_l967_d5ebaad8cd_3.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_214_882fa7d3f1, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_214_882fa7d3f1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_214_882fa7d3f1 = True
    try:
        value_5 = local_t2p_l967_d5ebaad8cd_3
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_5, value_6, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_214_e25b7e6410 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_214_e25b7e6410(state, local_t2p_l1015_0e45ce844a_0, local_t2p_l1016_c31e294762_1, local_t2p_l1017_9476119c8e_2, local_t2p_l1018_14cb2ba68c_3, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_214_e25b7e6410"
    if not _by_value:
        local_t2p_l1015_0e45ce844a_0 = local_t2p_l1015_0e45ce844a_0._value if not local_t2p_l1015_0e45ce844a_0._state else local_t2p_l1015_0e45ce844a_0.get()
        local_t2p_l1016_c31e294762_1 = local_t2p_l1016_c31e294762_1._value if not local_t2p_l1016_c31e294762_1._state else local_t2p_l1016_c31e294762_1.get()
        local_t2p_l1017_9476119c8e_2 = local_t2p_l1017_9476119c8e_2._value if not local_t2p_l1017_9476119c8e_2._state else local_t2p_l1017_9476119c8e_2.get()
        local_t2p_l1018_14cb2ba68c_3 = local_t2p_l1018_14cb2ba68c_3._value if not local_t2p_l1018_14cb2ba68c_3._state else local_t2p_l1018_14cb2ba68c_3.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_214_e25b7e6410, unit_5af20307eeeb, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_214_e25b7e6410:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_6 as unit_5af20307eeeb
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_214_e25b7e6410 = True
    try:
        value_5 = local_t2p_l1018_14cb2ba68c_3
        value_6 = local_t2p_l1018_14cb2ba68c_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, "@t2:async:21492:21503:parameterInput", True)
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_7, True)
        value_9 = local_t2p_l1018_14cb2ba68c_3
        value_10 = local_t2p_l1015_0e45ce844a_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l1016_c31e294762_1
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l1017_9476119c8e_2
        value_15 = _Cell(value_14)
        def value_16(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_214_3110b131ac(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_17 = capture0._value if not capture0._state else capture0.get()
                value_18 = _Cell(value_17)
                value_19 = capture1._value if not capture1._state else capture1.get()
                value_20 = _Cell(value_19)
                value_21 = capture2._value if not capture2._state else capture2.get()
                value_22 = _Cell(value_21)
                return value_16(value_18, value_20, value_22)
            return _Function(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_214_3110b131ac, invoke, clone, state._function_code(unit_5af20307eeeb.fn_vendor_cordis_src_fiber_ts_t2p_async_214_3110b131ac), (state, capture0, capture1, capture2,))
        value_23 = value_16(value_11, value_13, value_15)
        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_23, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_64dbb38ab9 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_255_64dbb38ab9(state, local_t2p_l1328_df27689e03_0, local_t2p_l1329_27b9b079a7_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_255_64dbb38ab9"
    if not _by_value:
        local_t2p_l1329_27b9b079a7_1 = local_t2p_l1329_27b9b079a7_1._value if not local_t2p_l1329_27b9b079a7_1._state else local_t2p_l1329_27b9b079a7_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_64dbb38ab9, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_64dbb38ab9:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_64dbb38ab9 = True
    try:
        value_3 = local_t2p_l1329_27b9b079a7_1
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_3, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_6d2be1caf7 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_255_6d2be1caf7(state, local_t2p_l1387_105cce1737_0, local_t2p_l1388_4c3a0f93fa_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_255_6d2be1caf7"
    if not _by_value:
        local_t2p_l1387_105cce1737_0 = local_t2p_l1387_105cce1737_0._value if not local_t2p_l1387_105cce1737_0._state else local_t2p_l1387_105cce1737_0.get()
        local_t2p_l1388_4c3a0f93fa_1 = local_t2p_l1388_4c3a0f93fa_1._value if not local_t2p_l1388_4c3a0f93fa_1._state else local_t2p_l1388_4c3a0f93fa_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_6d2be1caf7, unit_60fbd6d9aa40, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_6d2be1caf7:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_4 as unit_60fbd6d9aa40
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_6d2be1caf7 = True
    try:
        value_3 = local_t2p_l1388_4c3a0f93fa_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_3, "reason_25976", "reason", True, True)
        value_5 = local_t2p_l1388_4c3a0f93fa_1
        value_6 = local_t2p_l1387_105cce1737_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_255_d3c2fd42c6(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_255_d3c2fd42c6, invoke, clone, state._function_code(unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_async_255_d3c2fd42c6), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_04385d6e0b = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_255_04385d6e0b(state, local_t2p_l1441_1104785d51_0, local_t2p_l1442_929abd217e_1, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_255_04385d6e0b"
    if not _by_value:
        local_t2p_l1441_1104785d51_0 = local_t2p_l1441_1104785d51_0._value if not local_t2p_l1441_1104785d51_0._state else local_t2p_l1441_1104785d51_0.get()
        local_t2p_l1442_929abd217e_1 = local_t2p_l1442_929abd217e_1._value if not local_t2p_l1442_929abd217e_1._state else local_t2p_l1442_929abd217e_1.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_04385d6e0b, unit_4d00454b338b, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_04385d6e0b:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_5 as unit_4d00454b338b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_255_04385d6e0b = True
    try:
        value_3 = local_t2p_l1442_929abd217e_1
        value_4 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l1443_15e02f24ea_4 = value_4
        value_6 = local_t2p_l1443_15e02f24ea_4
        value_7 = "values"
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_6, value_8, True)
        local_t2p_l1444_54e75e0d24_9 = value_9
        value_11 = local_t2p_l1443_15e02f24ea_4
        value_12 = local_t2p_l1444_54e75e0d24_9
        value_13 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_11, value_12, True)
        local_t2p_l1445_e3624a5e63_13 = value_13
        value_15 = local_t2p_l1445_e3624a5e63_13
        value_16 = local_t2p_l1443_15e02f24ea_4
        value_17 = local_t2p_l1444_54e75e0d24_9
        value_18 = local_t2p_l1442_929abd217e_1
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_18, True)
        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_19, "committed", True)
        value_21 = _Cell(value_20)
        value_22 = _Vector([value_21], 1)
        local_t2p_l1446_00fdbe6111_22 = _Cell(value_22)
        value_24 = local_t2p_l1446_00fdbe6111_22
        value_25 = value_24
        value_26 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_15, value_16, value_17, value_25, True)
        value_27 = value_26
        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_27, True)
        value_29 = local_t2p_l1442_929abd217e_1
        value_30 = local_t2p_l1441_1104785d51_0
        value_31 = _Cell(value_30)
        def value_32(capture0):
            def invoke(argument1):
                return unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_255_ed17306e42(state, capture0, _Cell(argument1))
            def clone():
                value_33 = capture0._value if not capture0._state else capture0.get()
                value_34 = _Cell(value_33)
                return value_32(value_34)
            return _Function(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_255_ed17306e42, invoke, clone, state._function_code(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_255_ed17306e42), (state, capture0,))
        value_35 = value_32(value_31)
        value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_29, value_35, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_61eed70259 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_275_61eed70259(state, local_t2p_l1593_28a1848bf9_0, local_t2p_l1594_3dcc330c67_1, local_t2p_l1595_1da9b876fe_2, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_275_61eed70259"
    if not _by_value:
        local_t2p_l1593_28a1848bf9_0 = local_t2p_l1593_28a1848bf9_0._value if not local_t2p_l1593_28a1848bf9_0._state else local_t2p_l1593_28a1848bf9_0.get()
        local_t2p_l1594_3dcc330c67_1 = local_t2p_l1594_3dcc330c67_1._value if not local_t2p_l1594_3dcc330c67_1._state else local_t2p_l1594_3dcc330c67_1.get()
        local_t2p_l1595_1da9b876fe_2 = local_t2p_l1595_1da9b876fe_2._value if not local_t2p_l1595_1da9b876fe_2._state else local_t2p_l1595_1da9b876fe_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_61eed70259, unit_46d50e75275d, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_61eed70259:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_e as unit_46d50e75275d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_275_61eed70259 = True
    try:
        value_4 = local_t2p_l1595_1da9b876fe_2
        value_5 = local_t2p_l1593_28a1848bf9_0
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1594_3dcc330c67_1
        value_8 = _Cell(value_7)
        def value_9(capture0, capture1):
            def invoke(argument2):
                return unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_async_275_f97bc5b238(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_10 = capture0._value if not capture0._state else capture0.get()
                value_11 = _Cell(value_10)
                value_12 = capture1._value if not capture1._state else capture1.get()
                value_13 = _Cell(value_12)
                return value_9(value_11, value_13)
            return _Function(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_async_275_f97bc5b238, invoke, clone, state._function_code(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_async_275_f97bc5b238), (state, capture0, capture1,))
        value_14 = value_9(value_6, value_8)
        value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_4, value_14, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_d27a9c1200 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_274_d27a9c1200(state, local_t2p_l1612_1332455529_0, local_t2p_l1613_74a1aac59d_1, local_t2p_l1614_dc3e676bc8_2, _by_value=False) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_274_d27a9c1200"
    if not _by_value:
        local_t2p_l1612_1332455529_0 = local_t2p_l1612_1332455529_0._value if not local_t2p_l1612_1332455529_0._state else local_t2p_l1612_1332455529_0.get()
        local_t2p_l1613_74a1aac59d_1 = local_t2p_l1613_74a1aac59d_1._value if not local_t2p_l1613_74a1aac59d_1._state else local_t2p_l1613_74a1aac59d_1.get()
        local_t2p_l1614_dc3e676bc8_2 = local_t2p_l1614_dc3e676bc8_2._value if not local_t2p_l1614_dc3e676bc8_2._state else local_t2p_l1614_dc3e676bc8_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_d27a9c1200, unit_a28d0c353178, unit_cb6cd422308a
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_d27a9c1200:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_f as unit_cb6cd422308a
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_d27a9c1200 = True
    try:
        value_4 = local_t2p_l1614_dc3e676bc8_2
        value_5 = local_t2p_l1612_1332455529_0
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1613_74a1aac59d_1
        value_8 = _Cell(value_7)
        def value_9(capture0, capture1):
            def invoke(argument2):
                return unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_async_274_3f748b6e70(state, capture0, capture1, _Cell(argument2))
            def clone():
                value_10 = capture0._value if not capture0._state else capture0.get()
                value_11 = _storage._copy_e18b50ad06c684(value_10, True)
                value_12 = _Cell(value_11)
                value_13 = capture1._value if not capture1._state else capture1.get()
                value_14 = _Cell(value_13)
                return value_9(value_12, value_14)
            return _Function(unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_async_274_3f748b6e70, invoke, clone, state._function_code(unit_cb6cd422308a.fn_vendor_cordis_src_fiber_ts_t2p_async_274_3f748b6e70), (state, capture0, capture1,))
        value_15 = value_9(value_6, value_8)
        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_4, value_15, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2706_7df6934ca7 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_2706_7df6934ca7(state, local_t2p_l1669_9d7e7266e5_0, local_t2p_l1670_d1f716a6cc_1, local_t2p_l1671_6371ac42f6_2, local_t2p_l1672_81284dc594_3, local_t2p_l1673_422f307572_4, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2706_7df6934ca7"
    if not _by_value:
        local_t2p_l1669_9d7e7266e5_0 = local_t2p_l1669_9d7e7266e5_0._value if not local_t2p_l1669_9d7e7266e5_0._state else local_t2p_l1669_9d7e7266e5_0.get()
        local_t2p_l1670_d1f716a6cc_1 = local_t2p_l1670_d1f716a6cc_1._value if not local_t2p_l1670_d1f716a6cc_1._state else local_t2p_l1670_d1f716a6cc_1.get()
        local_t2p_l1671_6371ac42f6_2 = local_t2p_l1671_6371ac42f6_2._value if not local_t2p_l1671_6371ac42f6_2._state else local_t2p_l1671_6371ac42f6_2.get()
        local_t2p_l1673_422f307572_4 = local_t2p_l1673_422f307572_4._value if not local_t2p_l1673_422f307572_4._state else local_t2p_l1673_422f307572_4.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2706_7df6934ca7, unit_51fda80c043a, unit_60fbd6d9aa40
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2706_7df6934ca7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_4 as unit_60fbd6d9aa40
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2706_7df6934ca7 = True
    try:
        value_6 = local_t2p_l1669_9d7e7266e5_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l1673_422f307572_4
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l1670_d1f716a6cc_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l1671_6371ac42f6_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l1673_422f307572_4
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 0.0, True)
        value_16 = unit_60fbd6d9aa40.fn_vendor_cordis_src_fiber_ts_t2p_fn_27063__0dd143255a(state, value_7, value_9, value_11, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_met_f841036397 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_met_f841036397(state, local_t2p_l1728_bc9a76fea5_0, local_t2p_l1729_d5fb8267a7_1, local_t2p_l1730_05bb28ad5a_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_met_f841036397"
    if not _by_value:
        local_t2p_l1728_bc9a76fea5_0 = local_t2p_l1728_bc9a76fea5_0._value if not local_t2p_l1728_bc9a76fea5_0._state else local_t2p_l1728_bc9a76fea5_0.get()
        local_t2p_l1729_d5fb8267a7_1 = local_t2p_l1729_d5fb8267a7_1._value if not local_t2p_l1729_d5fb8267a7_1._state else local_t2p_l1729_d5fb8267a7_1.get()
        local_t2p_l1730_05bb28ad5a_2 = local_t2p_l1730_05bb28ad5a_2._value if not local_t2p_l1730_05bb28ad5a_2._state else local_t2p_l1730_05bb28ad5a_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_met_f841036397, unit_a28d0c353178, unit_f12dc68dab1e
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_met_f841036397:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_7 as unit_f12dc68dab1e
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_met_f841036397 = True
    try:
        value_4 = local_t2p_l1729_d5fb8267a7_1
        value_5 = local_t2p_l1730_05bb28ad5a_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_4, value_5, True)
        local_t2p_l1731_c24e0893ea_6 = value_6
        value_8 = None
        try:
            try:
                value_10 = local_t2p_l1731_c24e0893ea_6
                value_11 = local_t2p_l1728_bc9a76fea5_0
                value_12 = _Cell(value_11)
                def value_13(capture0):
                    def invoke(argument1):
                        return unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_265_26a63d628d(state, capture0, _Cell(argument1))
                    def clone():
                        value_14 = capture0._value if not capture0._state else capture0.get()
                        value_15 = _Cell(value_14)
                        return value_13(value_15)
                    return _Function(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_265_26a63d628d, invoke, clone, state._function_code(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_async_265_26a63d628d), (state, capture0,))
                value_16 = value_13(value_12)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_10, value_16, True)
                raise _Return(value_17)
            except _Thrown as value_9:
                if value_9.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l1732_87c7f8248c_17 = _Cell(value_9.value)
                    value_19 = local_t2p_l1731_c24e0893ea_6
                    value_20 = local_t2p_l1732_87c7f8248c_17._value if not local_t2p_l1732_87c7f8248c_17._state else local_t2p_l1732_87c7f8248c_17.get()
                    value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_19, value_20, True)
                    value_22 = local_t2p_l1731_c24e0893ea_6
                    value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_22, True)
                    raise _Return(value_23)
                else:
                    raise
        except BaseException as value_9:
            value_8 = value_9
        if not isinstance(value_8, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_8):
                    pass
            except BaseException as value_9:
                value_8 = value_9
        if value_8 is not None:
            raise value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_met_19bb418d67 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_met_19bb418d67(state, local_t2p_l1759_d77ab98d2b_0, local_t2p_l1760_a56754c5c5_1, local_t2p_l1761_226bbb179e_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_met_19bb418d67"
    if not _by_value:
        local_t2p_l1759_d77ab98d2b_0 = local_t2p_l1759_d77ab98d2b_0._value if not local_t2p_l1759_d77ab98d2b_0._state else local_t2p_l1759_d77ab98d2b_0.get()
        local_t2p_l1760_a56754c5c5_1 = local_t2p_l1760_a56754c5c5_1._value if not local_t2p_l1760_a56754c5c5_1._state else local_t2p_l1760_a56754c5c5_1.get()
        local_t2p_l1761_226bbb179e_2 = local_t2p_l1761_226bbb179e_2._value if not local_t2p_l1761_226bbb179e_2._state else local_t2p_l1761_226bbb179e_2.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_met_19bb418d67, unit_a28d0c353178, unit_ce1b27041777
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_met_19bb418d67:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_1 as unit_ce1b27041777
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_met_19bb418d67 = True
    try:
        value_4 = local_t2p_l1760_a56754c5c5_1
        value_5 = local_t2p_l1761_226bbb179e_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_4, value_5, True)
        local_t2p_l1762_7b5c061821_6 = value_6
        value_8 = None
        try:
            try:
                value_10 = local_t2p_l1762_7b5c061821_6
                value_11 = local_t2p_l1759_d77ab98d2b_0
                value_12 = _Cell(value_11)
                def value_13(capture0):
                    def invoke(argument1):
                        return unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_285_ef4c1d447b(state, capture0, _Cell(argument1))
                    def clone():
                        value_14 = capture0._value if not capture0._state else capture0.get()
                        value_15 = _Cell(value_14)
                        return value_13(value_15)
                    return _Function(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_285_ef4c1d447b, invoke, clone, state._function_code(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_285_ef4c1d447b), (state, capture0,))
                value_16 = value_13(value_12)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_10, value_16, True)
                raise _Return(value_17)
            except _Thrown as value_9:
                if value_9.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l1763_196a0fa073_17 = _Cell(value_9.value)
                    value_19 = local_t2p_l1762_7b5c061821_6
                    value_20 = local_t2p_l1763_196a0fa073_17._value if not local_t2p_l1763_196a0fa073_17._state else local_t2p_l1763_196a0fa073_17.get()
                    value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_19, value_20, True)
                    value_22 = local_t2p_l1762_7b5c061821_6
                    value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_22, True)
                    raise _Return(value_23)
                else:
                    raise
        except BaseException as value_9:
            value_8 = value_9
        if not isinstance(value_8, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_8):
                    pass
            except BaseException as value_9:
                value_8 = value_9
        if value_8 is not None:
            raise value_8
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_29_77e55f2642 = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_29_77e55f2642(state, local_t2p_l1858_9f52d502c9_0, local_t2p_l1859_4515f94886_1, local_t2p_l1860_88df748d5e_2, local_t2p_l1861_7f3083a11d_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_29_77e55f2642"
    if not _by_value:
        local_t2p_l1858_9f52d502c9_0 = local_t2p_l1858_9f52d502c9_0._value if not local_t2p_l1858_9f52d502c9_0._state else local_t2p_l1858_9f52d502c9_0.get()
        local_t2p_l1859_4515f94886_1 = local_t2p_l1859_4515f94886_1._value if not local_t2p_l1859_4515f94886_1._state else local_t2p_l1859_4515f94886_1.get()
        local_t2p_l1860_88df748d5e_2 = local_t2p_l1860_88df748d5e_2._value if not local_t2p_l1860_88df748d5e_2._state else local_t2p_l1860_88df748d5e_2.get()
        local_t2p_l1861_7f3083a11d_3 = local_t2p_l1861_7f3083a11d_3._value if not local_t2p_l1861_7f3083a11d_3._state else local_t2p_l1861_7f3083a11d_3.get()
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_29_77e55f2642, unit_3d0c4d3b503e, unit_46d50e75275d, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_adc6ddd27694, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_29_77e55f2642:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_e as unit_46d50e75275d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_29_77e55f2642 = True
    try:
        value_5 = local_t2p_l1861_7f3083a11d_3
        local_t2p_l1862_6ea945241b_5 = value_5
        value_7 = local_t2p_l1862_6ea945241b_5
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = _storage._equal_e18b50ad06c684(value_7, value_8)
        if value_9:
            value_11 = False
            value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_11,))
            value_10 = value_12
        else:
            value_13 = local_t2p_l1862_6ea945241b_5
            value_10 = value_13
        value_14 = value_10
        local_t2p_l1863_e76151f006_14 = value_14
        value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "fiber", False, True)
        local_t2p_l1864_a067946e3c_16 = value_16
        value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "loaded", False, True)
        local_t2p_l1865_3054ec7dc7_18 = value_18
        value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "resolved", False, True)
        local_t2p_l1866_e0aae943ee_20 = value_20
        value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "configRevision", False, True)
        local_t2p_l1867_e9ac9d80de_22 = value_22
        value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "epoch", False, True)
        local_t2p_l1868_f25c87dba6_24 = value_24
        value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "committed", False, True)
        local_t2p_l1869_cfd063d77a_26 = value_26
        value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "restarted", True, True)
        local_t2p_l1870_dd6130e573_28 = value_28
        value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "restart", False, True)
        local_t2p_l1871_31683406bd_30 = value_30
        value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "publish", False, True)
        local_t2p_l1872_ea13bd2ce0_32 = value_32
        value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "result", False, True)
        local_t2p_l1873_5d89422a0c_34 = value_34
        value_36 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "task", False, True)
        local_t2p_l1874_3c5f62cc84_36 = value_36
        value_38 = local_t2p_l1864_a067946e3c_16
        value_39 = local_t2p_l1859_4515f94886_1
        value_40 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_39, "ctx", True)
        value_41 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_40, "fiber", True)
        value_42 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_38, value_41, True)
        value_43 = local_t2p_l1864_a067946e3c_16
        value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_43, True)
        value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_44, "isDisposed", True)
        value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_45, True)
        if value_46:
            value_47 = state.global_vendor_cordis_src_fiber_ts_FiberError_63_2b874eed5f
            value_47 = value_47._value if not value_47._state else value_47.get()
            value_48 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_47, "FiberError", True)
            value_49 = "DISPOSED"
            value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_49,))
            value_51 = _Cell(value_50)
            value_52 = _Vector([value_51], 1)
            local_t2p_l1875_b917b22da8_52 = _Cell(value_52)
            value_54 = local_t2p_l1875_b917b22da8_52
            value_55 = value_54
            value_56 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_48, value_55, True)
            raise _Thrown("_exception_e18b50ad06c684", value_56, True)
        else:
            pass
        value_57 = local_t2p_l1865_3054ec7dc7_18
        value_58 = local_t2p_l1864_a067946e3c_16
        value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_58, True)
        value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_59, "_runner", True)
        value_61 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_60, "epoch", True)
        value_62 = state.global_vendor_cordis_src_fiber_ts_INACTIVE_6974_26baace0fb
        value_62 = value_62._value if not value_62._state else value_62.get()
        value_63 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_62, "INACTIVE", True)
        value_64 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_61, value_63, True)
        value_65 = not (value_64)
        value_66 = value_65
        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_66,))
        value_68 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_57, value_67, True)
        value_69 = local_t2p_l1866_e0aae943ee_20
        value_70 = local_t2p_l1865_3054ec7dc7_18
        value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_70, True)
        value_72 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_71, True)
        if value_72:
            value_74 = local_t2p_l1864_a067946e3c_16
            value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_74, True)
            local_t2p_l1876_600a8ef9d1_75 = value_75
            value_77 = local_t2p_l1876_600a8ef9d1_75
            value_78 = "resolveConfig"
            value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_78,))
            value_80 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_77, value_79, True)
            local_t2p_l1877_7db9bedb31_80 = value_80
            value_82 = local_t2p_l1876_600a8ef9d1_75
            value_83 = local_t2p_l1877_7db9bedb31_80
            value_84 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_82, value_83, True)
            local_t2p_l1878_8fe7fe1461_84 = value_84
            value_86 = local_t2p_l1878_8fe7fe1461_84
            value_87 = local_t2p_l1876_600a8ef9d1_75
            value_88 = local_t2p_l1877_7db9bedb31_80
            value_89 = local_t2p_l1860_88df748d5e_2
            value_90 = _Cell(value_89)
            value_91 = _Vector([value_90], 1)
            local_t2p_l1879_d1454baf46_91 = _Cell(value_91)
            value_93 = local_t2p_l1879_d1454baf46_91
            value_94 = value_93
            value_95 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_86, value_87, value_88, value_94, True)
            value_96 = value_95
            value_73 = value_96
        else:
            value_97 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
            value_73 = value_97
        value_98 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_69, value_73, True)
        value_99 = local_t2p_l1863_e76151f006_14
        value_100 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_99, True)
        value_101 = not (value_100)
        value_102 = value_101
        value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_102,))
        value_104 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_103, True)
        if value_104:
            value_105 = local_t2p_l1864_a067946e3c_16
            value_106 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_105, True)
            value_107 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_106, "context", True)
            local_t2p_l1880_657ac10569_107 = value_107
            value_109 = local_t2p_l1880_657ac10569_107
            value_110 = "emit"
            value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_110,))
            value_112 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_109, value_111, True)
            local_t2p_l1881_7b0c7ba553_112 = value_112
            value_114 = local_t2p_l1880_657ac10569_107
            value_115 = local_t2p_l1881_7b0c7ba553_112
            value_116 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_114, value_115, True)
            local_t2p_l1882_24408d83c1_116 = value_116
            value_118 = local_t2p_l1882_24408d83c1_116
            value_119 = local_t2p_l1880_657ac10569_107
            value_120 = local_t2p_l1881_7b0c7ba553_112
            value_121 = "internal/commit"
            value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_121,))
            value_123 = _Cell(value_122)
            value_124 = local_t2p_l1864_a067946e3c_16
            value_125 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_124, True)
            value_126 = _Cell(value_125)
            value_127 = local_t2p_l1860_88df748d5e_2
            value_128 = _Cell(value_127)
            value_129 = _Vector([value_123, value_126, value_128], 3)
            local_t2p_l1883_7eedaf20ca_129 = _Cell(value_129)
            value_131 = local_t2p_l1883_7eedaf20ca_129
            value_132 = value_131
            value_133 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_118, value_119, value_120, value_132, True)
            value_134 = value_133
        else:
            pass
        value_135 = local_t2p_l1864_a067946e3c_16
        value_136 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_135, True)
        local_t2p_l1884_e2935acd67_136 = value_136
        value_138 = "config"
        value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_138,))
        local_t2p_l1885_76ecdb8310_139 = value_139
        value_141 = local_t2p_l1860_88df748d5e_2
        local_t2p_l1886_7ac3c057ab_141 = value_141
        value_143 = local_t2p_l1884_e2935acd67_136
        value_144 = local_t2p_l1885_76ecdb8310_139
        value_145 = local_t2p_l1886_7ac3c057ab_141
        value_146 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_143, value_144, value_145, True, True)
        value_147 = local_t2p_l1886_7ac3c057ab_141
        value_148 = value_147
        value_149 = value_148
        value_150 = local_t2p_l1864_a067946e3c_16
        value_151 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_150, True)
        local_t2p_l1887_e8d24eeff2_151 = value_151
        value_153 = "_error"
        value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_153,))
        local_t2p_l1888_4a70e2bfc5_154 = value_154
        value_156 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        local_t2p_l1889_15e4a43fb1_156 = value_156
        value_158 = local_t2p_l1887_e8d24eeff2_151
        value_159 = local_t2p_l1888_4a70e2bfc5_154
        value_160 = local_t2p_l1889_15e4a43fb1_156
        value_161 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_158, value_159, value_160, True, True)
        value_162 = local_t2p_l1889_15e4a43fb1_156
        value_163 = value_162
        value_164 = value_163
        value_165 = local_t2p_l1867_e9ac9d80de_22
        value_166 = local_t2p_l1864_a067946e3c_16
        value_167 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_166, True)
        local_t2p_l1890_ed09ee3299_167 = value_167
        value_169 = "_configRevision"
        value_170 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_169,))
        local_t2p_l1891_a5f4bf42ff_170 = value_170
        value_172 = local_t2p_l1890_ed09ee3299_167
        value_173 = local_t2p_l1891_a5f4bf42ff_170
        value_174 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_172, value_173, True)
        value_175 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsToNumeric_156369____e775d3e885(state, value_174, True)
        local_t2p_l1892_7e834fefd5_175 = value_175
        value_177 = local_t2p_l1892_7e834fefd5_175
        value_178 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsNumericStep_157564____6ce8b6abcb(state, value_177, 1.0, True)
        local_t2p_l1893_8b144a1ce0_178 = value_178
        value_180 = local_t2p_l1890_ed09ee3299_167
        value_181 = local_t2p_l1891_a5f4bf42ff_170
        value_182 = local_t2p_l1893_8b144a1ce0_178
        value_183 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_180, value_181, value_182, True, True)
        value_184 = local_t2p_l1893_8b144a1ce0_178
        value_185 = value_184
        value_186 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_165, value_185, True)
        value_187 = local_t2p_l1868_f25c87dba6_24
        value_188 = local_t2p_l1864_a067946e3c_16
        value_189 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_188, True)
        value_190 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_189, "_runner", True)
        value_191 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_190, "epoch", True)
        value_192 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_187, value_191, True)
        value_193 = local_t2p_l1869_cfd063d77a_26
        value_194 = local_t2p_l1864_a067946e3c_16
        value_195 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_194, True)
        value_196 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_195, "committed", True)
        value_197 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_193, value_196, True)
        value_198 = local_t2p_l1870_dd6130e573_28
        value_199 = False
        value_200 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_199,))
        value_201 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_198, value_200, True)
        value_202 = local_t2p_l1871_31683406bd_30
        value_203 = local_t2p_l1858_9f52d502c9_0
        value_204 = _Cell(value_203)
        value_205 = local_t2p_l1864_a067946e3c_16
        value_206 = _Cell(value_205)
        value_207 = local_t2p_l1870_dd6130e573_28
        value_208 = _Cell(value_207)
        def value_209(capture0, capture1, capture2):
            def invoke(argument3, argument4, argument5, argument6):
                return unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_call_3004_87444eae45(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_210 = capture0._value if not capture0._state else capture0.get()
                value_211 = _Cell(value_210)
                value_212 = capture1._value if not capture1._state else capture1.get()
                value_213 = _Cell(value_212)
                value_214 = capture2._value if not capture2._state else capture2.get()
                value_215 = _Cell(value_214)
                return value_209(value_211, value_213, value_215)
            return _Function(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_call_3004_87444eae45, invoke, clone, state._function_code(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_call_3004_87444eae45), (state, capture0, capture1, capture2,))
        value_216 = value_209(value_204, value_206, value_208)
        value_217 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "restart", 0.0, "", False, True, value_216, True)
        value_218 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_202, value_217, True)
        value_219 = local_t2p_l1872_ea13bd2ce0_32
        value_220 = local_t2p_l1858_9f52d502c9_0
        value_221 = _Cell(value_220)
        value_222 = local_t2p_l1864_a067946e3c_16
        value_223 = _Cell(value_222)
        value_224 = local_t2p_l1866_e0aae943ee_20
        value_225 = _Cell(value_224)
        value_226 = local_t2p_l1867_e9ac9d80de_22
        value_227 = _Cell(value_226)
        value_228 = local_t2p_l1868_f25c87dba6_24
        value_229 = _Cell(value_228)
        value_230 = local_t2p_l1869_cfd063d77a_26
        value_231 = _Cell(value_230)
        value_232 = local_t2p_l1870_dd6130e573_28
        value_233 = _Cell(value_232)
        def value_234(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
            def invoke(argument7, argument8, argument9, argument10):
                return unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_call_3012_eb42d845ef(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7), _Cell(argument8), _Cell(argument9), _Cell(argument10))
            def clone():
                value_235 = capture0._value if not capture0._state else capture0.get()
                value_236 = _Cell(value_235)
                value_237 = capture1._value if not capture1._state else capture1.get()
                value_238 = _Cell(value_237)
                value_239 = capture2._value if not capture2._state else capture2.get()
                value_240 = _Cell(value_239)
                value_241 = capture3._value if not capture3._state else capture3.get()
                value_242 = _Cell(value_241)
                value_243 = capture4._value if not capture4._state else capture4.get()
                value_244 = _Cell(value_243)
                value_245 = capture5._value if not capture5._state else capture5.get()
                value_246 = _Cell(value_245)
                value_247 = capture6._value if not capture6._state else capture6.get()
                value_248 = _Cell(value_247)
                return value_234(value_236, value_238, value_240, value_242, value_244, value_246, value_248)
            return _Function(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_call_3012_eb42d845ef, invoke, clone, state._function_code(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_call_3012_eb42d845ef), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
        value_249 = value_234(value_221, value_223, value_225, value_227, value_229, value_231, value_233)
        value_250 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "publish", 0.0, "", False, True, value_249, True)
        value_251 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_219, value_250, True)
        value_252 = local_t2p_l1873_5d89422a0c_34
        value_253 = local_t2p_l1865_3054ec7dc7_18
        value_254 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_253, True)
        value_255 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_254, True)
        if value_255:
            value_257 = local_t2p_l1864_a067946e3c_16
            value_258 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_257, True)
            value_259 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_258, "context", True)
            local_t2p_l1894_2c10ac8920_259 = value_259
            value_261 = local_t2p_l1894_2c10ac8920_259
            value_262 = "waterfall"
            value_263 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_262,))
            value_264 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_261, value_263, True)
            local_t2p_l1895_7046e2934f_264 = value_264
            value_266 = local_t2p_l1894_2c10ac8920_259
            value_267 = local_t2p_l1895_7046e2934f_264
            value_268 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_266, value_267, True)
            local_t2p_l1896_d8e19aa529_268 = value_268
            value_270 = local_t2p_l1896_d8e19aa529_268
            value_271 = local_t2p_l1894_2c10ac8920_259
            value_272 = local_t2p_l1895_7046e2934f_264
            value_273 = local_t2p_l1864_a067946e3c_16
            value_274 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_273, True)
            value_275 = _Cell(value_274)
            value_276 = "internal/update"
            value_277 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_276,))
            value_278 = _Cell(value_277)
            value_279 = local_t2p_l1866_e0aae943ee_20
            value_280 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_279, True)
            value_281 = _Cell(value_280)
            value_282 = local_t2p_l1871_31683406bd_30
            value_283 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_282, True)
            value_284 = _Cell(value_283)
            value_285 = _Vector([value_275, value_278, value_281, value_284], 4)
            local_t2p_l1897_b3d2fb176d_285 = _Cell(value_285)
            value_287 = local_t2p_l1897_b3d2fb176d_285
            value_288 = value_287
            value_289 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_270, value_271, value_272, value_288, True)
            value_290 = value_289
            value_256 = value_290
        else:
            value_291 = local_t2p_l1871_31683406bd_30
            value_292 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_291, True)
            value_293 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_294 = _Vector([], 0)
            local_t2p_l1898_567562dcd4_294 = _Cell(value_294)
            value_296 = local_t2p_l1898_567562dcd4_294
            value_297 = value_296
            value_298 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_292, value_293, value_297, "restart", True, True)
            value_256 = value_298
        value_299 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_252, value_256, True)
        value_300 = local_t2p_l1873_5d89422a0c_34
        value_301 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_300, True)
        value_302 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
        value_303 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_301, value_302, True)
        value_304 = value_303
        value_305 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_304,))
        value_306 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_305, True)
        if value_306:
            value_307 = local_t2p_l1872_ea13bd2ce0_32
            value_308 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_307, True)
            value_309 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_310 = _Vector([], 0)
            local_t2p_l1899_e0223ac5aa_310 = _Cell(value_310)
            value_312 = local_t2p_l1899_e0223ac5aa_310
            value_313 = value_312
            value_314 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_308, value_309, value_313, "publish", True, True)
            value_315 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            raise _Return(value_315)
        else:
            pass
        value_316 = local_t2p_l1874_3c5f62cc84_36
        value_317 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Promise", True, True)
        local_t2p_l1900_6b9eb2f883_317 = value_317
        value_319 = local_t2p_l1900_6b9eb2f883_317
        value_320 = "resolve"
        value_321 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_320,))
        value_322 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_319, value_321, True)
        local_t2p_l1901_1e9e4abafe_322 = value_322
        value_324 = local_t2p_l1900_6b9eb2f883_317
        value_325 = local_t2p_l1901_1e9e4abafe_322
        value_326 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_324, value_325, True)
        local_t2p_l1902_d8903ce474_326 = value_326
        value_328 = local_t2p_l1902_d8903ce474_326
        value_329 = local_t2p_l1900_6b9eb2f883_317
        value_330 = local_t2p_l1901_1e9e4abafe_322
        value_331 = local_t2p_l1873_5d89422a0c_34
        value_332 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_331, True)
        value_333 = _Cell(value_332)
        value_334 = _Vector([value_333], 1)
        local_t2p_l1903_468bfb5cb5_334 = _Cell(value_334)
        value_336 = local_t2p_l1903_468bfb5cb5_334
        value_337 = value_336
        value_338 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_328, value_329, value_330, value_337, True)
        value_339 = value_338
        local_t2p_l1904_b6d0284e8d_339 = value_339
        value_341 = local_t2p_l1904_b6d0284e8d_339
        value_342 = "then"
        value_343 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_342,))
        value_344 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_341, value_343, True)
        local_t2p_l1905_5545156cf8_344 = value_344
        value_346 = local_t2p_l1904_b6d0284e8d_339
        value_347 = local_t2p_l1905_5545156cf8_344
        value_348 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_346, value_347, True)
        local_t2p_l1906_a90da381cf_348 = value_348
        value_350 = local_t2p_l1906_a90da381cf_348
        value_351 = local_t2p_l1904_b6d0284e8d_339
        value_352 = local_t2p_l1905_5545156cf8_344
        value_353 = local_t2p_l1872_ea13bd2ce0_32
        value_354 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_353, True)
        value_355 = _Cell(value_354)
        value_356 = _Vector([value_355], 1)
        local_t2p_l1907_0528553063_356 = _Cell(value_356)
        value_358 = local_t2p_l1907_0528553063_356
        value_359 = value_358
        value_360 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_350, value_351, value_352, value_359, True)
        value_361 = value_360
        value_362 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_316, value_361, True)
        value_363 = local_t2p_l1874_3c5f62cc84_36
        value_364 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_363, True)
        local_t2p_l1908_5cafaa0419_364 = value_364
        value_366 = local_t2p_l1908_5cafaa0419_364
        value_367 = "catch"
        value_368 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_367,))
        value_369 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_366, value_368, True)
        local_t2p_l1909_ee6cc7fb0c_369 = value_369
        value_371 = local_t2p_l1908_5cafaa0419_364
        value_372 = local_t2p_l1909_ee6cc7fb0c_369
        value_373 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_371, value_372, True)
        local_t2p_l1910_b534dde5ce_373 = value_373
        value_375 = local_t2p_l1910_b534dde5ce_373
        value_376 = local_t2p_l1908_5cafaa0419_364
        value_377 = local_t2p_l1909_ee6cc7fb0c_369
        value_378 = local_t2p_l1858_9f52d502c9_0
        value_379 = _Cell(value_378)
        def value_380(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_call_3090_f18b23bc27(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_381 = capture0._value if not capture0._state else capture0.get()
                value_382 = _Cell(value_381)
                return value_380(value_382)
            return _Function(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_call_3090_f18b23bc27, invoke, clone, state._function_code(unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_call_3090_f18b23bc27), (state, capture0,))
        value_383 = value_380(value_379)
        value_384 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 0.0, "", False, True, value_383, True)
        value_385 = _Cell(value_384)
        value_386 = _Vector([value_385], 1)
        local_t2p_l1911_b649cd1f4c_386 = _Cell(value_386)
        value_388 = local_t2p_l1911_b649cd1f4c_386
        value_389 = value_388
        value_390 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_375, value_376, value_377, value_389, True)
        value_391 = value_390
        value_392 = local_t2p_l1874_3c5f62cc84_36
        value_393 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_392, True)
        raise _Return(value_393)
        value_394 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_394)
        return None
    except _Return as returned:
        return returned.value
