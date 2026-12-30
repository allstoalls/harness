# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_utils_ts_t2p_call_558__2d4717b96c = False
def fn_vendor_cordis_src_utils_ts_t2p_call_558__2d4717b96c(state, local_t2p_l416_80449e707c_0, local_t2p_l417_d86c330bbb_1, local_t2p_l418_86f5d81ddc_2, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_call_558__2d4717b96c"
    if not _by_value:
        local_t2p_l416_80449e707c_0 = local_t2p_l416_80449e707c_0._value if not local_t2p_l416_80449e707c_0._state else local_t2p_l416_80449e707c_0.get()
        local_t2p_l417_d86c330bbb_1 = local_t2p_l417_d86c330bbb_1._value if not local_t2p_l417_d86c330bbb_1._state else local_t2p_l417_d86c330bbb_1.get()
        local_t2p_l418_86f5d81ddc_2 = local_t2p_l418_86f5d81ddc_2._value if not local_t2p_l418_86f5d81ddc_2._state else local_t2p_l418_86f5d81ddc_2.get()
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_call_558__2d4717b96c, unit_51fda80c043a, unit_6411b0b63bec
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_call_558__2d4717b96c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_f as unit_6411b0b63bec
        _linked_fn_vendor_cordis_src_utils_ts_t2p_call_558__2d4717b96c = True
    try:
        value_4 = local_t2p_l416_80449e707c_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l417_d86c330bbb_1
        value_7 = local_t2p_l418_86f5d81ddc_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = unit_6411b0b63bec.fn_vendor_cordis_src_utils_ts_t2p_method_55_cbb2a4d1df(state, value_5, value_6, value_8, True)
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_a4ca9fa58d = False
def fn_vendor_cordis_src_utils_ts_t2p_call_vend_a4ca9fa58d(state, local_t2p_l471_c83676c4ec_0, local_t2p_l472_0e053d156a_1, local_t2p_l473_c953517ffb_2, local_t2p_l474_1c07885d0b_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_call_vend_a4ca9fa58d"
    if not _by_value:
        local_t2p_l471_c83676c4ec_0 = local_t2p_l471_c83676c4ec_0._value if not local_t2p_l471_c83676c4ec_0._state else local_t2p_l471_c83676c4ec_0.get()
        local_t2p_l472_0e053d156a_1 = local_t2p_l472_0e053d156a_1._value if not local_t2p_l472_0e053d156a_1._state else local_t2p_l472_0e053d156a_1.get()
        local_t2p_l474_1c07885d0b_3 = local_t2p_l474_1c07885d0b_3._value if not local_t2p_l474_1c07885d0b_3._state else local_t2p_l474_1c07885d0b_3.get()
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_a4ca9fa58d, unit_51fda80c043a, unit_6411b0b63bec
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_a4ca9fa58d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_f as unit_6411b0b63bec
        _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_a4ca9fa58d = True
    try:
        value_5 = local_t2p_l472_0e053d156a_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l474_1c07885d0b_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l471_c83676c4ec_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l474_1c07885d0b_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_6411b0b63bec.fn_vendor_cordis_src_utils_ts_isObject_3682_89717c46b3(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_7452ad9f0c = False
def fn_vendor_cordis_src_utils_ts_t2p_call_vend_7452ad9f0c(state, local_t2p_l560_5d6fc149fa_0, local_t2p_l561_b018810c9d_1, local_t2p_l562_5ff29ab6b7_2, local_t2p_l563_4270d02cdb_3, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_call_vend_7452ad9f0c"
    if not _by_value:
        local_t2p_l560_5d6fc149fa_0 = local_t2p_l560_5d6fc149fa_0._value if not local_t2p_l560_5d6fc149fa_0._state else local_t2p_l560_5d6fc149fa_0.get()
        local_t2p_l561_b018810c9d_1 = local_t2p_l561_b018810c9d_1._value if not local_t2p_l561_b018810c9d_1._state else local_t2p_l561_b018810c9d_1.get()
        local_t2p_l563_4270d02cdb_3 = local_t2p_l563_4270d02cdb_3._value if not local_t2p_l563_4270d02cdb_3._state else local_t2p_l563_4270d02cdb_3.get()
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_7452ad9f0c, unit_51fda80c043a, unit_f0446fde00dd
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_7452ad9f0c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_6 as unit_f0446fde00dd
        _linked_fn_vendor_cordis_src_utils_ts_t2p_call_vend_7452ad9f0c = True
    try:
        value_5 = local_t2p_l561_b018810c9d_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l563_4270d02cdb_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l560_5d6fc149fa_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l563_4270d02cdb_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_f0446fde00dd.fn_vendor_cordis_src_utils_ts_normalizeServ_070342c72e(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_call_8755_e153a35111 = False
def fn_vendor_cordis_src_utils_ts_t2p_call_8755_e153a35111(state, local_t2p_l676_0cbaeab165_0, local_t2p_l677_94601467aa_1, local_t2p_l678_6c87c6a3ff_2, local_t2p_l679_59386d15de_3, local_t2p_l680_60d4bff0cf_4, local_t2p_l681_68a5fc9c41_5, local_t2p_l682_ba80ab6d2f_6, _by_value=False):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_call_8755_e153a35111"
    if not _by_value:
        local_t2p_l676_0cbaeab165_0 = local_t2p_l676_0cbaeab165_0._value if not local_t2p_l676_0cbaeab165_0._state else local_t2p_l676_0cbaeab165_0.get()
        local_t2p_l677_94601467aa_1 = local_t2p_l677_94601467aa_1._value if not local_t2p_l677_94601467aa_1._state else local_t2p_l677_94601467aa_1.get()
        local_t2p_l678_6c87c6a3ff_2 = local_t2p_l678_6c87c6a3ff_2._value if not local_t2p_l678_6c87c6a3ff_2._state else local_t2p_l678_6c87c6a3ff_2.get()
        local_t2p_l679_59386d15de_3 = local_t2p_l679_59386d15de_3._value if not local_t2p_l679_59386d15de_3._state else local_t2p_l679_59386d15de_3.get()
        local_t2p_l680_60d4bff0cf_4 = local_t2p_l680_60d4bff0cf_4._value if not local_t2p_l680_60d4bff0cf_4._state else local_t2p_l680_60d4bff0cf_4.get()
        local_t2p_l682_ba80ab6d2f_6 = local_t2p_l682_ba80ab6d2f_6._value if not local_t2p_l682_ba80ab6d2f_6._state else local_t2p_l682_ba80ab6d2f_6.get()
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_call_8755_e153a35111, unit_51fda80c043a, unit_80b983c76c91
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_call_8755_e153a35111:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_7 as unit_80b983c76c91
        _linked_fn_vendor_cordis_src_utils_ts_t2p_call_8755_e153a35111 = True
    try:
        value_8 = local_t2p_l676_0cbaeab165_0
        value_9 = local_t2p_l677_94601467aa_1
        value_10 = local_t2p_l678_6c87c6a3ff_2
        value_11 = local_t2p_l682_ba80ab6d2f_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l679_59386d15de_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l680_60d4bff0cf_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l682_ba80ab6d2f_6
        value_18 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_17, 0.0, True)
        value_19 = local_t2p_l682_ba80ab6d2f_6
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 1.0, True)
        value_21 = local_t2p_l682_ba80ab6d2f_6
        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_21, 2.0, True)
        value_23 = unit_80b983c76c91.fn_vendor_cordis_src_utils_ts_t2p_fn_8755___976e75c2d7(state, value_8, value_9, value_10, value_12, value_14, value_16, value_18, value_20, value_22, True)
        return value_23
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_2b88ec87c2 = False
def fn_vendor_cordis_src_utils_ts_t2p_export_ve_2b88ec87c2(state):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_export_ve_2b88ec87c2"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_2b88ec87c2, unit_649f50c0bf97, unit_73e301235121
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_2b88ec87c2:
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_2 as unit_649f50c0bf97
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_vendor_cordis_src_utils_ts_t2p_export_ve_2b88ec87c2 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_649f50c0bf97.fn_vendor_cordis_src_utils_ts_t2p_call_vend_312acbc1bd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_649f50c0bf97.fn_vendor_cordis_src_utils_ts_t2p_call_vend_312acbc1bd, invoke, clone, state._function_code(unit_649f50c0bf97.fn_vendor_cordis_src_utils_ts_t2p_call_vend_312acbc1bd), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "vendor_cordis_src_utils_ts:10539", "composeError", 1.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value
