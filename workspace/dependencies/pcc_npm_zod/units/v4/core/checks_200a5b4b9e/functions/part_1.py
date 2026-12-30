# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_e2ea08b54b = False
def fn____npm_cache_packages_e149b34141797f1bdf_e2ea08b54b(state, local_t2p_l200_41909c15b8_0, local_t2p_l201_6cec617665_1, local_t2p_l202_29620d5fd4_2, local_t2p_l203_4e0e49947a_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e2ea08b54b"
    if not _by_value:
        local_t2p_l200_41909c15b8_0 = local_t2p_l200_41909c15b8_0._value if not local_t2p_l200_41909c15b8_0._state else local_t2p_l200_41909c15b8_0.get()
        local_t2p_l201_6cec617665_1 = local_t2p_l201_6cec617665_1._value if not local_t2p_l201_6cec617665_1._state else local_t2p_l201_6cec617665_1.get()
        local_t2p_l203_4e0e49947a_3 = local_t2p_l203_4e0e49947a_3._value if not local_t2p_l203_4e0e49947a_3._state else local_t2p_l203_4e0e49947a_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e2ea08b54b, unit_3b63b15b2615, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e2ea08b54b:
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_2 as unit_3b63b15b2615
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e2ea08b54b = True
    try:
        value_5 = local_t2p_l203_4e0e49947a_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l200_41909c15b8_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l201_6cec617665_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l203_4e0e49947a_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l203_4e0e49947a_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_3b63b15b2615.fn____npm_cache_packages_e149b34141797f1bdf_925cdd2780(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3289f12f35 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3289f12f35(state, local_t2p_l265_b22032509d_0, local_t2p_l266_fee92970db_1, local_t2p_l267_652bd99482_2, local_t2p_l268_7121389634_3, local_t2p_l269_2fffba3d24_4, local_t2p_l270_e75ef8568a_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3289f12f35"
    if not _by_value:
        local_t2p_l265_b22032509d_0 = local_t2p_l265_b22032509d_0._value if not local_t2p_l265_b22032509d_0._state else local_t2p_l265_b22032509d_0.get()
        local_t2p_l266_fee92970db_1 = local_t2p_l266_fee92970db_1._value if not local_t2p_l266_fee92970db_1._state else local_t2p_l266_fee92970db_1.get()
        local_t2p_l267_652bd99482_2 = local_t2p_l267_652bd99482_2._value if not local_t2p_l267_652bd99482_2._state else local_t2p_l267_652bd99482_2.get()
        local_t2p_l268_7121389634_3 = local_t2p_l268_7121389634_3._value if not local_t2p_l268_7121389634_3._state else local_t2p_l268_7121389634_3.get()
        local_t2p_l270_e75ef8568a_5 = local_t2p_l270_e75ef8568a_5._value if not local_t2p_l270_e75ef8568a_5._state else local_t2p_l270_e75ef8568a_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3289f12f35, unit_1ecf3afdf6fe, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3289f12f35:
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_0 as unit_1ecf3afdf6fe
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3289f12f35 = True
    try:
        value_7 = local_t2p_l265_b22032509d_0
        value_8 = local_t2p_l266_fee92970db_1
        value_9 = local_t2p_l270_e75ef8568a_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l267_652bd99482_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l268_7121389634_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l270_e75ef8568a_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = unit_1ecf3afdf6fe.fn____npm_cache_packages_e149b34141797f1bdf_34506e30a5(state, value_7, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_63f5637195 = False
def fn____npm_cache_packages_e149b34141797f1bdf_63f5637195(state, local_t2p_l331_04a0b96ad3_0, local_t2p_l332_2e8e5cea2c_1, local_t2p_l333_c4a0bbdee7_2, local_t2p_l334_b526001ead_3, local_t2p_l335_a902c26e78_4, local_t2p_l336_38fbb941ca_5, local_t2p_l337_e2a8cb9c5b_6, local_t2p_l338_73e917c1d2_7, local_t2p_l339_697156627f_8, local_t2p_l340_8671252379_9, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_63f5637195"
    if not _by_value:
        local_t2p_l331_04a0b96ad3_0 = local_t2p_l331_04a0b96ad3_0._value if not local_t2p_l331_04a0b96ad3_0._state else local_t2p_l331_04a0b96ad3_0.get()
        local_t2p_l332_2e8e5cea2c_1 = local_t2p_l332_2e8e5cea2c_1._value if not local_t2p_l332_2e8e5cea2c_1._state else local_t2p_l332_2e8e5cea2c_1.get()
        local_t2p_l333_c4a0bbdee7_2 = local_t2p_l333_c4a0bbdee7_2._value if not local_t2p_l333_c4a0bbdee7_2._state else local_t2p_l333_c4a0bbdee7_2.get()
        local_t2p_l334_b526001ead_3 = local_t2p_l334_b526001ead_3._value if not local_t2p_l334_b526001ead_3._state else local_t2p_l334_b526001ead_3.get()
        local_t2p_l335_a902c26e78_4 = local_t2p_l335_a902c26e78_4._value if not local_t2p_l335_a902c26e78_4._state else local_t2p_l335_a902c26e78_4.get()
        local_t2p_l336_38fbb941ca_5 = local_t2p_l336_38fbb941ca_5._value if not local_t2p_l336_38fbb941ca_5._state else local_t2p_l336_38fbb941ca_5.get()
        local_t2p_l337_e2a8cb9c5b_6 = local_t2p_l337_e2a8cb9c5b_6._value if not local_t2p_l337_e2a8cb9c5b_6._state else local_t2p_l337_e2a8cb9c5b_6.get()
        local_t2p_l338_73e917c1d2_7 = local_t2p_l338_73e917c1d2_7._value if not local_t2p_l338_73e917c1d2_7._state else local_t2p_l338_73e917c1d2_7.get()
        local_t2p_l340_8671252379_9 = local_t2p_l340_8671252379_9._value if not local_t2p_l340_8671252379_9._state else local_t2p_l340_8671252379_9.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_63f5637195, unit_51fda80c043a, unit_782ed6e3d340
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_63f5637195:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_5 as unit_782ed6e3d340
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_63f5637195 = True
    try:
        value_11 = local_t2p_l331_04a0b96ad3_0
        value_12 = local_t2p_l332_2e8e5cea2c_1
        value_13 = local_t2p_l333_c4a0bbdee7_2
        value_14 = local_t2p_l334_b526001ead_3
        value_15 = local_t2p_l335_a902c26e78_4
        value_16 = local_t2p_l336_38fbb941ca_5
        value_17 = local_t2p_l340_8671252379_9
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l337_e2a8cb9c5b_6
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l338_73e917c1d2_7
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l340_8671252379_9
        value_24 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_23, 0.0, True)
        value_25 = unit_782ed6e3d340.fn____npm_cache_packages_e149b34141797f1bdf_3534bb4281(state, value_11, value_12, value_13, value_14, value_15, value_16, value_18, value_20, value_22, value_24, True)
        return value_25
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3f931ef839 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3f931ef839(state, local_t2p_l549_ee579b0f4e_0, local_t2p_l550_f2642d36b1_1, local_t2p_l551_4aa9d21e64_2, local_t2p_l552_26016538c9_3, local_t2p_l553_2a47907632_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3f931ef839"
    if not _by_value:
        local_t2p_l552_26016538c9_3 = local_t2p_l552_26016538c9_3._value if not local_t2p_l552_26016538c9_3._state else local_t2p_l552_26016538c9_3.get()
        local_t2p_l553_2a47907632_4 = local_t2p_l553_2a47907632_4._value if not local_t2p_l553_2a47907632_4._state else local_t2p_l553_2a47907632_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3f931ef839, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_cf0af30de88f, unit_d79bc5f7d0bd, unit_fa6768f26563, unit_fe3700ffc78b
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3f931ef839:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_9 as unit_fe3700ffc78b
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3f931ef839 = True
    try:
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "_a", True, True)
        local_t2p_l554_0f472eb6b2_6 = value_6
        value_8 = local_t2p_l554_0f472eb6b2_6
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_8, value_9, True)
        value_11 = state.global____npm_cache_packages_e149b34141797f1bdf_60155db9a6
        value_11 = value_11._value if not value_11._state else value_11.get()
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_11, "$ZodCheck", True)
        local_t2p_l555_dfdcbc3755_12 = value_12
        value_14 = local_t2p_l555_dfdcbc3755_12
        value_15 = "init"
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
        value_17 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_14, value_16, True)
        local_t2p_l556_15b400df29_17 = value_17
        value_19 = local_t2p_l555_dfdcbc3755_12
        value_20 = local_t2p_l556_15b400df29_17
        value_21 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_19, value_20, True)
        local_t2p_l557_e2803761bd_21 = value_21
        value_23 = local_t2p_l557_e2803761bd_21
        value_24 = local_t2p_l555_dfdcbc3755_12
        value_25 = local_t2p_l556_15b400df29_17
        value_26 = local_t2p_l552_26016538c9_3
        value_27 = _Cell(value_26)
        value_28 = local_t2p_l553_2a47907632_4
        value_29 = _Cell(value_28)
        value_30 = _Vector([value_27, value_29], 2)
        local_t2p_l558_a50ee4c0e6_30 = _Cell(value_30)
        value_32 = local_t2p_l558_a50ee4c0e6_30
        value_33 = value_32
        value_34 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_23, value_24, value_25, value_33, True)
        value_35 = value_34
        value_36 = local_t2p_l552_26016538c9_3
        value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_36, "_zod", True)
        value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_37, "def", True)
        local_t2p_l559_2c535902bc_38 = value_38
        value_40 = local_t2p_l554_0f472eb6b2_6
        value_41 = local_t2p_l559_2c535902bc_38
        value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_40, value_41, True)
        value_43 = local_t2p_l559_2c535902bc_38
        value_44 = value_43
        value_45 = value_44
        value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_45, "when", True)
        local_t2p_l560_5d6fc149fa_46 = value_46
        value_48 = local_t2p_l560_5d6fc149fa_46
        value_49 = value_48.tag
        value_50 = value_49 == 0
        value_51 = value_50
        if not value_50:
            value_52 = local_t2p_l560_5d6fc149fa_46
            value_53 = value_52.tag
            value_54 = value_53 == 1
            value_51 = value_54
        if value_51:
            value_56 = local_t2p_l554_0f472eb6b2_6
            value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_56, True)
            local_t2p_l561_b018810c9d_57 = value_57
            value_59 = "when"
            value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
            local_t2p_l562_5ff29ab6b7_60 = value_60
            value_62 = state.global____npm_cache_packages_e149b34141797f1bdf_9cfa64eddc
            value_62 = value_62._value if not value_62._state else value_62.get()
            value_63 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_62, "_whenHasSize", True)
            local_t2p_l563_4270d02cdb_63 = value_63
            value_65 = local_t2p_l561_b018810c9d_57
            value_66 = local_t2p_l562_5ff29ab6b7_60
            value_67 = local_t2p_l563_4270d02cdb_63
            value_68 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_65, value_66, value_67, True, True)
            value_69 = local_t2p_l563_4270d02cdb_63
            value_70 = value_69
            value_71 = value_70
            value_55 = value_71
        else:
            value_72 = local_t2p_l560_5d6fc149fa_46
            value_55 = value_72
        value_73 = value_55
        value_74 = local_t2p_l552_26016538c9_3
        value_75 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_74, "_zod", True)
        local_t2p_l564_efa1141083_75 = value_75
        value_77 = "check"
        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_77,))
        local_t2p_l565_579a05e406_78 = value_78
        value_80 = local_t2p_l552_26016538c9_3
        value_81 = _Cell(value_80)
        value_82 = local_t2p_l553_2a47907632_4
        value_83 = _Cell(value_82)
        def value_84(capture0, capture1):
            def invoke(argument2, argument3, argument4, argument5):
                return unit_fe3700ffc78b.fn____npm_cache_packages_e149b34141797f1bdf_ee294eb8cb(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
            def clone():
                value_85 = capture0._value if not capture0._state else capture0.get()
                value_86 = _storage._copy_e18b50ad06c684(value_85, True)
                value_87 = _Cell(value_86)
                value_88 = capture1._value if not capture1._state else capture1.get()
                value_89 = _storage._copy_e18b50ad06c684(value_88, True)
                value_90 = _Cell(value_89)
                return value_84(value_87, value_90)
            return _Function(unit_fe3700ffc78b.fn____npm_cache_packages_e149b34141797f1bdf_ee294eb8cb, invoke, clone, state._function_code(unit_fe3700ffc78b.fn____npm_cache_packages_e149b34141797f1bdf_ee294eb8cb), (state, capture0, capture1,))
        value_91 = value_84(value_81, value_83)
        value_92 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(payload) => {\n        const input = payload.value;\n        const size = input.size;\n        if (size === def.size)\n            return;\n        const tooBig = size > def.size;\n        payload.issues.push({\n            origin: util.getSizableOrigin(input),\n            ...(tooBig ? { code: \"too_big\", maximum: def.size } : { code: \"too_small\", minimum: def.size }),\n            inclusive: true,\n            exact: true,\n            input: payload.value,\n            inst,\n            continue: !def.abort,\n        });\n    }", False, True, value_91, True)
        local_t2p_l566_9f1d9cc683_92 = value_92
        value_94 = local_t2p_l564_efa1141083_75
        value_95 = local_t2p_l565_579a05e406_78
        value_96 = local_t2p_l566_9f1d9cc683_92
        value_97 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_94, value_95, value_96, True, True)
        value_98 = local_t2p_l566_9f1d9cc683_92
        value_99 = value_98
        value_100 = value_99
        value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_101
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3bf5484c6d = False
def fn____npm_cache_packages_e149b34141797f1bdf_3bf5484c6d(state, local_t2p_l836_70b0063153_0, local_t2p_l837_b176fe1916_1, local_t2p_l838_d87e7a1018_2, local_t2p_l839_a396722b54_3, local_t2p_l840_306f836722_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3bf5484c6d"
    if not _by_value:
        local_t2p_l839_a396722b54_3 = local_t2p_l839_a396722b54_3._value if not local_t2p_l839_a396722b54_3._state else local_t2p_l839_a396722b54_3.get()
        local_t2p_l840_306f836722_4 = local_t2p_l840_306f836722_4._value if not local_t2p_l840_306f836722_4._state else local_t2p_l840_306f836722_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3bf5484c6d, unit_0fd696333616, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_cf0af30de88f, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3bf5484c6d:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3bf5484c6d = True
    try:
        value_6 = local_t2p_l840_306f836722_4
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "pattern", True)
        local_t2p_l841_64d3f155f0_7 = value_7
        value_9 = local_t2p_l841_64d3f155f0_7
        value_10 = value_9.tag
        value_11 = value_10 == 0
        value_12 = value_11
        if not value_11:
            value_13 = local_t2p_l841_64d3f155f0_7
            value_14 = value_13.tag
            value_15 = value_14 == 1
            value_12 = value_15
        if value_12:
            value_17 = local_t2p_l840_306f836722_4
            local_t2p_l842_6642327029_17 = value_17
            value_19 = "pattern"
            value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
            local_t2p_l843_fa5e63dcb0_20 = value_20
            value_22 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814
            value_22 = value_22._value if not value_22._state else value_22.get()
            value_23 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_22, True)
            value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, "lowercase", True)
            local_t2p_l844_629c53ca5e_24 = value_24
            value_26 = local_t2p_l842_6642327029_17
            value_27 = local_t2p_l843_fa5e63dcb0_20
            value_28 = local_t2p_l844_629c53ca5e_24
            value_29 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_26, value_27, value_28, True, True)
            value_30 = local_t2p_l844_629c53ca5e_24
            value_31 = value_30
            value_32 = value_31
            value_16 = value_32
        else:
            value_33 = local_t2p_l841_64d3f155f0_7
            value_16 = value_33
        value_34 = value_16
        value_35 = state.global____npm_cache_packages_e149b34141797f1bdf_e24e17c973
        value_35 = value_35._value if not value_35._state else value_35.get()
        value_36 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_35, "$ZodCheckStringFormat", True)
        local_t2p_l845_203952d32f_36 = value_36
        value_38 = local_t2p_l845_203952d32f_36
        value_39 = "init"
        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
        value_41 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_38, value_40, True)
        local_t2p_l846_4f06959680_41 = value_41
        value_43 = local_t2p_l845_203952d32f_36
        value_44 = local_t2p_l846_4f06959680_41
        value_45 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_43, value_44, True)
        local_t2p_l847_6e7a22aa7c_45 = value_45
        value_47 = local_t2p_l847_6e7a22aa7c_45
        value_48 = local_t2p_l845_203952d32f_36
        value_49 = local_t2p_l846_4f06959680_41
        value_50 = local_t2p_l839_a396722b54_3
        value_51 = _Cell(value_50)
        value_52 = local_t2p_l840_306f836722_4
        value_53 = _Cell(value_52)
        value_54 = _Vector([value_51, value_53], 2)
        local_t2p_l848_a567c30fd7_54 = _Cell(value_54)
        value_56 = local_t2p_l848_a567c30fd7_54
        value_57 = value_56
        value_58 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_47, value_48, value_49, value_57, True)
        value_59 = value_58
        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_60
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1ff667282f = False
def fn____npm_cache_packages_e149b34141797f1bdf_1ff667282f(state, local_t2p_l960_822107ecc4_0, local_t2p_l961_2d46d8b4ae_1, local_t2p_l962_0bd80b9ec5_2, local_t2p_l963_56f6105e34_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1ff667282f"
    if not _by_value:
        local_t2p_l960_822107ecc4_0 = local_t2p_l960_822107ecc4_0._value if not local_t2p_l960_822107ecc4_0._state else local_t2p_l960_822107ecc4_0.get()
        local_t2p_l961_2d46d8b4ae_1 = local_t2p_l961_2d46d8b4ae_1._value if not local_t2p_l961_2d46d8b4ae_1._state else local_t2p_l961_2d46d8b4ae_1.get()
        local_t2p_l963_56f6105e34_3 = local_t2p_l963_56f6105e34_3._value if not local_t2p_l963_56f6105e34_3._state else local_t2p_l963_56f6105e34_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1ff667282f, unit_51fda80c043a, unit_bb69ec3ff107
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1ff667282f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_e as unit_bb69ec3ff107
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1ff667282f = True
    try:
        value_5 = local_t2p_l963_56f6105e34_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l960_822107ecc4_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l961_2d46d8b4ae_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l963_56f6105e34_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l963_56f6105e34_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_bb69ec3ff107.fn____npm_cache_packages_e149b34141797f1bdf_41cdc61f2f(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_965c6b7658 = False
def fn____npm_cache_packages_e149b34141797f1bdf_965c6b7658(state, local_t2p_l1075_ffeb29e619_0, local_t2p_l1076_f52cbb6b74_1, local_t2p_l1077_62f6da52b6_2, local_t2p_l1078_67d9741ce8_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_965c6b7658"
    if not _by_value:
        local_t2p_l1075_ffeb29e619_0 = local_t2p_l1075_ffeb29e619_0._value if not local_t2p_l1075_ffeb29e619_0._state else local_t2p_l1075_ffeb29e619_0.get()
        local_t2p_l1076_f52cbb6b74_1 = local_t2p_l1076_f52cbb6b74_1._value if not local_t2p_l1076_f52cbb6b74_1._state else local_t2p_l1076_f52cbb6b74_1.get()
        local_t2p_l1077_62f6da52b6_2 = local_t2p_l1077_62f6da52b6_2._value if not local_t2p_l1077_62f6da52b6_2._state else local_t2p_l1077_62f6da52b6_2.get()
        local_t2p_l1078_67d9741ce8_3 = local_t2p_l1078_67d9741ce8_3._value if not local_t2p_l1078_67d9741ce8_3._state else local_t2p_l1078_67d9741ce8_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_965c6b7658, unit_34334cf39871, unit_9c1b629d12e9
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_965c6b7658:
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_f as unit_34334cf39871
        from pcc_js.runtime.units.runtime_source import generator_efec86af95 as unit_9c1b629d12e9
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_965c6b7658 = True
    try:
        value_5 = local_t2p_l1076_f52cbb6b74_1
        value_6 = local_t2p_l1077_62f6da52b6_2
        value_7 = local_t2p_l1078_67d9741ce8_3
        value_8 = local_t2p_l1075_ffeb29e619_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_34334cf39871.fn____npm_cache_packages_e149b34141797f1bdf_2c94457f35(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _storage._copy_e18b50ad06c684(value_11, True)
                value_13 = _Cell(value_12)
                return value_10(value_13)
            return _Function(unit_34334cf39871.fn____npm_cache_packages_e149b34141797f1bdf_2c94457f35, invoke, clone, state._function_code(unit_34334cf39871.fn____npm_cache_packages_e149b34141797f1bdf_2c94457f35), (state, capture0,))
        value_14 = value_10(value_9)
        value_15 = unit_9c1b629d12e9.fn_t2p_rt_generator_ts_jsGeneratorCreate_65_9839b7a450(state, value_5, value_6, value_7, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4d23f2e9dc = False
def fn____npm_cache_packages_e149b34141797f1bdf_4d23f2e9dc(state, local_t2p_l1263_ded13b6c2a_0, local_t2p_l1264_205ab2dc4c_1, local_t2p_l1265_ed8f8ec145_2, local_t2p_l1266_4b898b4f34_3, local_t2p_l1267_d33e6ac9cb_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4d23f2e9dc"
    if not _by_value:
        local_t2p_l1266_4b898b4f34_3 = local_t2p_l1266_4b898b4f34_3._value if not local_t2p_l1266_4b898b4f34_3._state else local_t2p_l1266_4b898b4f34_3.get()
        local_t2p_l1267_d33e6ac9cb_4 = local_t2p_l1267_d33e6ac9cb_4._value if not local_t2p_l1267_d33e6ac9cb_4._state else local_t2p_l1267_d33e6ac9cb_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4d23f2e9dc, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac97b36f10d7, unit_cf0af30de88f, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4d23f2e9dc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_4 as unit_ac97b36f10d7
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4d23f2e9dc = True
    try:
        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_60155db9a6
        value_6 = value_6._value if not value_6._state else value_6.get()
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_6, "$ZodCheck", True)
        local_t2p_l1268_099379b84d_7 = value_7
        value_9 = local_t2p_l1268_099379b84d_7
        value_10 = "init"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l1269_3d3f5a42c0_12 = value_12
        value_14 = local_t2p_l1268_099379b84d_7
        value_15 = local_t2p_l1269_3d3f5a42c0_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l1270_8ea8a6f395_16 = value_16
        value_18 = local_t2p_l1270_8ea8a6f395_16
        value_19 = local_t2p_l1268_099379b84d_7
        value_20 = local_t2p_l1269_3d3f5a42c0_12
        value_21 = local_t2p_l1266_4b898b4f34_3
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l1267_d33e6ac9cb_4
        value_24 = _Cell(value_23)
        value_25 = _Vector([value_22, value_24], 2)
        local_t2p_l1271_b9456dd8da_25 = _Cell(value_25)
        value_27 = local_t2p_l1271_b9456dd8da_25
        value_28 = value_27
        value_29 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_28, True)
        value_30 = value_29
        value_31 = local_t2p_l1266_4b898b4f34_3
        value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_31, "_zod", True)
        local_t2p_l1272_9f2f24446b_32 = value_32
        value_34 = "check"
        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
        local_t2p_l1273_f9a4ae6046_35 = value_35
        value_37 = local_t2p_l1267_d33e6ac9cb_4
        value_38 = _Cell(value_37)
        def value_39(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_ac97b36f10d7.fn____npm_cache_packages_e149b34141797f1bdf_d21dc3e47e(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_40 = capture0._value if not capture0._state else capture0.get()
                value_41 = _storage._copy_e18b50ad06c684(value_40, True)
                value_42 = _Cell(value_41)
                return value_39(value_42)
            return _Function(unit_ac97b36f10d7.fn____npm_cache_packages_e149b34141797f1bdf_d21dc3e47e, invoke, clone, state._function_code(unit_ac97b36f10d7.fn____npm_cache_packages_e149b34141797f1bdf_d21dc3e47e), (state, capture0,))
        value_43 = value_39(value_38)
        value_44 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(payload) => {\n        payload.value = def.tx(payload.value);\n    }", False, True, value_43, True)
        local_t2p_l1274_8901729a71_44 = value_44
        value_46 = local_t2p_l1272_9f2f24446b_32
        value_47 = local_t2p_l1273_f9a4ae6046_35
        value_48 = local_t2p_l1274_8901729a71_44
        value_49 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_46, value_47, value_48, True, True)
        value_50 = local_t2p_l1274_8901729a71_44
        value_51 = value_50
        value_52 = value_51
        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_53
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_555b0fb2b2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_555b0fb2b2(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_555b0fb2b2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_555b0fb2b2, unit_cf0af30de88f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_555b0fb2b2:
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_555b0fb2b2 = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_e24e17c973
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5130d9b0bb = False
def fn____npm_cache_packages_e149b34141797f1bdf_5130d9b0bb(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5130d9b0bb"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5130d9b0bb, unit_cf0af30de88f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5130d9b0bb:
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5130d9b0bb = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_cfa366087c
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d81a26b070 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d81a26b070(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d81a26b070"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d81a26b070, unit_34334cf39871, unit_5f1acd6a945c, unit_a3ec58c45c64, unit_bb69ec3ff107, unit_cf0af30de88f, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d81a26b070:
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_f as unit_34334cf39871
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_7 as unit_a3ec58c45c64
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_e as unit_bb69ec3ff107
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d81a26b070 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_8c89678a12
        value_1 = value_1._value if not value_1._state else value_1.get()
        def value_2():
            def invoke():
                return unit_a3ec58c45c64.fn____npm_cache_packages_e149b34141797f1bdf_bd5085a924(state)
            def clone():
                return value_2()
            return _Function(unit_a3ec58c45c64.fn____npm_cache_packages_e149b34141797f1bdf_bd5085a924, invoke, clone, state._function_code(unit_a3ec58c45c64.fn____npm_cache_packages_e149b34141797f1bdf_bd5085a924), (state, ))
        value_3 = value_2()
        def value_4():
            def invoke():
                return unit_34334cf39871.fn____npm_cache_packages_e149b34141797f1bdf_5f51a75998(state)
            def clone():
                return value_4()
            return _Function(unit_34334cf39871.fn____npm_cache_packages_e149b34141797f1bdf_5f51a75998, invoke, clone, state._function_code(unit_34334cf39871.fn____npm_cache_packages_e149b34141797f1bdf_5f51a75998), (state, ))
        value_5 = value_4()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleConfigure_4875__aba4a9a57c(state, value_1, value_3, value_5, True)
        value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_8c89678a12
        value_7 = value_7._value if not value_7._state else value_7.get()
        def value_8():
            def invoke():
                return unit_bb69ec3ff107.fn____npm_cache_packages_e149b34141797f1bdf_e6b6d2b213(state)
            def clone():
                return value_8()
            return _Function(unit_bb69ec3ff107.fn____npm_cache_packages_e149b34141797f1bdf_e6b6d2b213, invoke, clone, state._function_code(unit_bb69ec3ff107.fn____npm_cache_packages_e149b34141797f1bdf_e6b6d2b213), (state, ))
        value_9 = value_8()
        def value_10():
            def invoke():
                return unit_a3ec58c45c64.fn____npm_cache_packages_e149b34141797f1bdf_1174f8ec96(state)
            def clone():
                return value_10()
            return _Function(unit_a3ec58c45c64.fn____npm_cache_packages_e149b34141797f1bdf_1174f8ec96, invoke, clone, state._function_code(unit_a3ec58c45c64.fn____npm_cache_packages_e149b34141797f1bdf_1174f8ec96), (state, ))
        value_11 = value_10()
        value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleExports_e8b085077c(state, value_7, value_9, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c5d27145f7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c5d27145f7(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c5d27145f7"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c5d27145f7, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c5d27145f7:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c5d27145f7 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "$ZodCheckUpperCase", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ca53a245c6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ca53a245c6(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ca53a245c6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ca53a245c6, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ca53a245c6:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ca53a245c6 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "$ZodCheckMimeType", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9b8e1e5843 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9b8e1e5843(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9b8e1e5843"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b8e1e5843, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b8e1e5843:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b8e1e5843 = True
    try:
        value_1 = _Vector([], 0)
        local_t2p_l0_f2d30b3280_1 = _Cell(value_1)
        value_3 = local_t2p_l0_f2d30b3280_1
        value_4 = value_3
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleNew_2069____adae88c456(state, value_4, True)
        return value_5
        return None
    except _Return as returned:
        return returned.value
