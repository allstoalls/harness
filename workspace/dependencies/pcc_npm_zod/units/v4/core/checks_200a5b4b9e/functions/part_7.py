# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_bd5085a924 = False
def fn____npm_cache_packages_e149b34141797f1bdf_bd5085a924(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bd5085a924"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bd5085a924, unit_05c5b9600a1d, unit_0fd696333616, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bd5085a924:
        from pcc_npm_zod.units.v4.core import core_16267fbb1d as unit_05c5b9600a1d
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bd5085a924 = True
    try:
        value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812
        value_1 = value_1._value if not value_1._state else value_1.get()
        value_2 = _Cell(value_1)
        value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814
        value_3 = value_3._value if not value_3._state else value_3.get()
        value_4 = _Cell(value_3)
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = _Cell(value_5)
        value_7 = _Vector([value_2, value_4, value_6], 3)
        local_t2p_l108_d9cd7b3475_7 = _Cell(value_7)
        value_9 = local_t2p_l108_d9cd7b3475_7
        return value_9
        return None
    except _Return as returned:
        return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_1174f8ec96(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1174f8ec96"
    try:
        value_1 = _Vector([], 0)
        local_t2p_l110_ea352cdc7a_1 = _Cell(value_1)
        value_3 = local_t2p_l110_ea352cdc7a_1
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3d0ab44cea = False
def fn____npm_cache_packages_e149b34141797f1bdf_3d0ab44cea(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3d0ab44cea"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3d0ab44cea, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3d0ab44cea:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3d0ab44cea = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_884132627d = False
def fn____npm_cache_packages_e149b34141797f1bdf_884132627d(state, local_t2p_l595_702cd2a90c_0, local_t2p_l596_a29b823e1a_1, local_t2p_l597_1c17ea01e4_2, local_t2p_l598_9c43c683aa_3, local_t2p_l599_5709d435a3_4, local_t2p_l600_fe6a3b0fe8_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_884132627d"
    if not _by_value:
        local_t2p_l595_702cd2a90c_0 = local_t2p_l595_702cd2a90c_0._value if not local_t2p_l595_702cd2a90c_0._state else local_t2p_l595_702cd2a90c_0.get()
        local_t2p_l596_a29b823e1a_1 = local_t2p_l596_a29b823e1a_1._value if not local_t2p_l596_a29b823e1a_1._state else local_t2p_l596_a29b823e1a_1.get()
        local_t2p_l597_1c17ea01e4_2 = local_t2p_l597_1c17ea01e4_2._value if not local_t2p_l597_1c17ea01e4_2._state else local_t2p_l597_1c17ea01e4_2.get()
        local_t2p_l598_9c43c683aa_3 = local_t2p_l598_9c43c683aa_3._value if not local_t2p_l598_9c43c683aa_3._state else local_t2p_l598_9c43c683aa_3.get()
        local_t2p_l600_fe6a3b0fe8_5 = local_t2p_l600_fe6a3b0fe8_5._value if not local_t2p_l600_fe6a3b0fe8_5._state else local_t2p_l600_fe6a3b0fe8_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_884132627d, unit_51fda80c043a, unit_fe3700ffc78b
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_884132627d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_9 as unit_fe3700ffc78b
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_884132627d = True
    try:
        value_7 = local_t2p_l595_702cd2a90c_0
        value_8 = local_t2p_l596_a29b823e1a_1
        value_9 = local_t2p_l600_fe6a3b0fe8_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l597_1c17ea01e4_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l598_9c43c683aa_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l600_fe6a3b0fe8_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = unit_fe3700ffc78b.fn____npm_cache_packages_e149b34141797f1bdf_a3b8ce4ecc(state, value_7, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_077e461ccf = False
def fn____npm_cache_packages_e149b34141797f1bdf_077e461ccf(state, local_t2p_l623_9ee99d117b_0, local_t2p_l624_a8286437f2_1, local_t2p_l625_0c37b66775_2, local_t2p_l626_61cc1c48af_3, local_t2p_l627_ec02110cf1_4, local_t2p_l628_7e537a3793_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_077e461ccf"
    if not _by_value:
        local_t2p_l623_9ee99d117b_0 = local_t2p_l623_9ee99d117b_0._value if not local_t2p_l623_9ee99d117b_0._state else local_t2p_l623_9ee99d117b_0.get()
        local_t2p_l624_a8286437f2_1 = local_t2p_l624_a8286437f2_1._value if not local_t2p_l624_a8286437f2_1._state else local_t2p_l624_a8286437f2_1.get()
        local_t2p_l628_7e537a3793_5 = local_t2p_l628_7e537a3793_5._value if not local_t2p_l628_7e537a3793_5._state else local_t2p_l628_7e537a3793_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_077e461ccf, unit_232313f05355, unit_27fa1200fdb8, unit_51fda80c043a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_077e461ccf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_077e461ccf = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "input", False, True)
        local_t2p_l629_84820646ce_7 = value_7
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "units", False, True)
        local_t2p_l630_3cf3c6f06c_9 = value_9
        value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "length", False, True)
        local_t2p_l631_a651988f89_11 = value_11
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "origin", False, True)
        local_t2p_l632_8be0073996_13 = value_13
        value_15 = local_t2p_l629_84820646ce_7
        value_16 = local_t2p_l628_7e537a3793_5
        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_16, "value", True)
        value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_15, value_17, True)
        value_19 = local_t2p_l630_3cf3c6f06c_9
        value_20 = local_t2p_l629_84820646ce_7
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20, True)
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "length", True)
        value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_19, value_22, True)
        value_24 = local_t2p_l631_a651988f89_11
        value_25 = local_t2p_l629_84820646ce_7
        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_25, True)
        value_27 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_26, True)
        value_28 = value_27
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
        value_30 = "string"
        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
        value_32 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_29, value_31, True)
        value_33 = value_32
        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_33,))
        local_t2p_l633_e0a42c7c9f_34 = _Cell(value_34)
        while True:
            value_36 = True
            if not value_36:
                break
            try:
                value_37 = local_t2p_l633_e0a42c7c9f_34._value if not local_t2p_l633_e0a42c7c9f_34._state else local_t2p_l633_e0a42c7c9f_34.get()
                value_38 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_37, True)
                if value_38:
                    value_39 = local_t2p_l630_3cf3c6f06c_9
                    value_40 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_39, True)
                    value_41 = local_t2p_l624_a8286437f2_1
                    value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_41, "minimum", True)
                    value_43 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_40, value_42, "Ge", True)
                    value_44 = value_43
                    value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_44,))
                    local_t2p_l633_e0a42c7c9f_34._value = value_45
                    local_t2p_l633_e0a42c7c9f_34._state = 0
                else:
                    raise _Break()
                value_46 = local_t2p_l633_e0a42c7c9f_34._value if not local_t2p_l633_e0a42c7c9f_34._state else local_t2p_l633_e0a42c7c9f_34.get()
                value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_46, True)
                if value_47:
                    value_48 = local_t2p_l630_3cf3c6f06c_9
                    value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_48, True)
                    value_50 = local_t2p_l624_a8286437f2_1
                    value_51 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_50, "minimum", True)
                    value_52 = 2.0
                    value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_52,))
                    value_54 = unit_de618a50001c.fn_t2p_rt_core_ts_jsMultiply_370511____61f7abd00d(state, value_51, value_53, True)
                    value_55 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_49, value_54, "Lt", True)
                    value_56 = value_55
                    value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_56,))
                    local_t2p_l633_e0a42c7c9f_34._value = value_57
                    local_t2p_l633_e0a42c7c9f_34._state = 0
                else:
                    raise _Break()
                raise _Break()
            except _Continue:
                pass
            except _Break:
                break
            try:
                pass
            except _Continue:
                continue
            except _Break:
                break
        value_58 = local_t2p_l633_e0a42c7c9f_34._value if not local_t2p_l633_e0a42c7c9f_34._state else local_t2p_l633_e0a42c7c9f_34.get()
        value_59 = value_58
        value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_59, True)
        if value_60:
            value_62 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
            value_62 = value_62._value if not value_62._state else value_62.get()
            value_63 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_62, True)
            local_t2p_l634_a026369f9e_63 = value_63
            value_65 = local_t2p_l634_a026369f9e_63
            value_66 = "codePointLength"
            value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_66,))
            value_68 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_65, value_67, True)
            local_t2p_l635_82f0ee5a18_68 = value_68
            value_70 = local_t2p_l634_a026369f9e_63
            value_71 = local_t2p_l635_82f0ee5a18_68
            value_72 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_70, value_71, True)
            local_t2p_l636_6650c94c34_72 = value_72
            value_74 = local_t2p_l636_6650c94c34_72
            value_75 = local_t2p_l634_a026369f9e_63
            value_76 = local_t2p_l635_82f0ee5a18_68
            value_77 = local_t2p_l629_84820646ce_7
            value_78 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_77, True)
            value_79 = _Cell(value_78)
            value_80 = _Vector([value_79], 1)
            local_t2p_l637_47b830c661_80 = _Cell(value_80)
            value_82 = local_t2p_l637_47b830c661_80
            value_83 = value_82
            value_84 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_74, value_75, value_76, value_83, True)
            value_85 = value_84
            value_61 = value_85
        else:
            value_86 = local_t2p_l630_3cf3c6f06c_9
            value_87 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_86, True)
            value_61 = value_87
        value_88 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_24, value_61, True)
        value_89 = local_t2p_l631_a651988f89_11
        value_90 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_89, True)
        value_91 = local_t2p_l624_a8286437f2_1
        value_92 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_91, "minimum", True)
        value_93 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRelational_371362____bcab9ade95(state, value_90, value_92, "Ge", True)
        value_94 = value_93
        value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_94,))
        value_96 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_95, True)
        if value_96:
            value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            return value_97
        else:
            pass
        value_98 = local_t2p_l632_8be0073996_13
        value_99 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd
        value_99 = value_99._value if not value_99._state else value_99.get()
        value_100 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_99, True)
        local_t2p_l638_6444e06f1d_100 = value_100
        value_102 = local_t2p_l638_6444e06f1d_100
        value_103 = "getLengthableOrigin"
        value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_103,))
        value_105 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_102, value_104, True)
        local_t2p_l639_d53044111a_105 = value_105
        value_107 = local_t2p_l638_6444e06f1d_100
        value_108 = local_t2p_l639_d53044111a_105
        value_109 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_107, value_108, True)
        local_t2p_l640_85f8367caa_109 = value_109
        value_111 = local_t2p_l640_85f8367caa_109
        value_112 = local_t2p_l638_6444e06f1d_100
        value_113 = local_t2p_l639_d53044111a_105
        value_114 = local_t2p_l629_84820646ce_7
        value_115 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_114, True)
        value_116 = _Cell(value_115)
        value_117 = _Vector([value_116], 1)
        local_t2p_l641_85da2fe7a1_117 = _Cell(value_117)
        value_119 = local_t2p_l641_85da2fe7a1_117
        value_120 = value_119
        value_121 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_111, value_112, value_113, value_120, True)
        value_122 = value_121
        value_123 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_98, value_122, True)
        value_124 = local_t2p_l628_7e537a3793_5
        value_125 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_124, "issues", True)
        local_t2p_l642_998f1173c8_125 = value_125
        value_127 = local_t2p_l642_998f1173c8_125
        value_128 = "push"
        value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_128,))
        value_130 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_127, value_129, True)
        local_t2p_l643_9b82357b6d_130 = value_130
        value_132 = local_t2p_l642_998f1173c8_125
        value_133 = local_t2p_l643_9b82357b6d_130
        value_134 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_132, value_133, True)
        local_t2p_l644_1fb6468999_134 = value_134
        value_136 = local_t2p_l644_1fb6468999_134
        value_137 = local_t2p_l642_998f1173c8_125
        value_138 = local_t2p_l643_9b82357b6d_130
        value_139 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l645_e74e9d1d11_139 = value_139
        value_141 = local_t2p_l645_e74e9d1d11_139
        value_142 = local_t2p_l632_8be0073996_13
        value_143 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_142, True)
        value_144 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_141, "origin", value_143, True)
        value_145 = local_t2p_l645_e74e9d1d11_139
        value_146 = "too_small"
        value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_146,))
        value_148 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_145, "code", value_147, True)
        value_149 = local_t2p_l645_e74e9d1d11_139
        value_150 = local_t2p_l624_a8286437f2_1
        value_151 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_150, "minimum", True)
        value_152 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_149, "minimum", value_151, True)
        value_153 = local_t2p_l645_e74e9d1d11_139
        value_154 = True
        value_155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_154,))
        value_156 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_153, "inclusive", value_155, True)
        value_157 = local_t2p_l645_e74e9d1d11_139
        value_158 = local_t2p_l629_84820646ce_7
        value_159 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_158, True)
        value_160 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_157, "input", value_159, True)
        value_161 = local_t2p_l645_e74e9d1d11_139
        value_162 = local_t2p_l623_9ee99d117b_0
        value_163 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_161, "inst", value_162, True)
        value_164 = local_t2p_l645_e74e9d1d11_139
        value_165 = local_t2p_l624_a8286437f2_1
        value_166 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_165, "abort", True)
        value_167 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_166, True)
        value_168 = not (value_167)
        value_169 = value_168
        value_170 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_169,))
        value_171 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_164, "continue", value_170, True)
        value_172 = local_t2p_l645_e74e9d1d11_139
        value_173 = value_172
        value_174 = _Cell(value_173)
        value_175 = _Vector([value_174], 1)
        local_t2p_l646_9f9576e58c_175 = _Cell(value_175)
        value_177 = local_t2p_l646_9f9576e58c_175
        value_178 = value_177
        value_179 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_136, value_137, value_138, value_178, True)
        value_180 = value_179
        value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_181
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c96d14d33a = False
def fn____npm_cache_packages_e149b34141797f1bdf_c96d14d33a(state, local_t2p_l932_91bedf4b7a_0, local_t2p_l933_33669da8e1_1, local_t2p_l934_aad8be63d6_2, local_t2p_l935_a115a2bb49_3, local_t2p_l936_06c9f58fca_4, local_t2p_l937_05a72c8605_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c96d14d33a"
    if not _by_value:
        local_t2p_l932_91bedf4b7a_0 = local_t2p_l932_91bedf4b7a_0._value if not local_t2p_l932_91bedf4b7a_0._state else local_t2p_l932_91bedf4b7a_0.get()
        local_t2p_l933_33669da8e1_1 = local_t2p_l933_33669da8e1_1._value if not local_t2p_l933_33669da8e1_1._state else local_t2p_l933_33669da8e1_1.get()
        local_t2p_l934_aad8be63d6_2 = local_t2p_l934_aad8be63d6_2._value if not local_t2p_l934_aad8be63d6_2._state else local_t2p_l934_aad8be63d6_2.get()
        local_t2p_l935_a115a2bb49_3 = local_t2p_l935_a115a2bb49_3._value if not local_t2p_l935_a115a2bb49_3._state else local_t2p_l935_a115a2bb49_3.get()
        local_t2p_l937_05a72c8605_5 = local_t2p_l937_05a72c8605_5._value if not local_t2p_l937_05a72c8605_5._state else local_t2p_l937_05a72c8605_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c96d14d33a, unit_51fda80c043a, unit_a92caf34bf34
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c96d14d33a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_8 as unit_a92caf34bf34
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c96d14d33a = True
    try:
        value_7 = local_t2p_l932_91bedf4b7a_0
        value_8 = local_t2p_l933_33669da8e1_1
        value_9 = local_t2p_l937_05a72c8605_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l934_aad8be63d6_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l935_a115a2bb49_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l937_05a72c8605_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = unit_a92caf34bf34.fn____npm_cache_packages_e149b34141797f1bdf_c18d37e28c(state, value_7, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_20bc08f370 = False
def fn____npm_cache_packages_e149b34141797f1bdf_20bc08f370(state, local_t2p_l1097_e0f447ecb2_0, local_t2p_l1098_5d247c8d0c_1, local_t2p_l1099_8ad209721c_2, local_t2p_l1100_f951e1fb31_3, local_t2p_l1101_34f40f1705_4, local_t2p_l1102_f3c56e2d52_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_20bc08f370"
    if not _by_value:
        local_t2p_l1097_e0f447ecb2_0 = local_t2p_l1097_e0f447ecb2_0._value if not local_t2p_l1097_e0f447ecb2_0._state else local_t2p_l1097_e0f447ecb2_0.get()
        local_t2p_l1098_5d247c8d0c_1 = local_t2p_l1098_5d247c8d0c_1._value if not local_t2p_l1098_5d247c8d0c_1._state else local_t2p_l1098_5d247c8d0c_1.get()
        local_t2p_l1099_8ad209721c_2 = local_t2p_l1099_8ad209721c_2._value if not local_t2p_l1099_8ad209721c_2._state else local_t2p_l1099_8ad209721c_2.get()
        local_t2p_l1100_f951e1fb31_3 = local_t2p_l1100_f951e1fb31_3._value if not local_t2p_l1100_f951e1fb31_3._state else local_t2p_l1100_f951e1fb31_3.get()
        local_t2p_l1102_f3c56e2d52_5 = local_t2p_l1102_f3c56e2d52_5._value if not local_t2p_l1102_f3c56e2d52_5._state else local_t2p_l1102_f3c56e2d52_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_20bc08f370, unit_24be71d3a32a, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_20bc08f370:
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_c as unit_24be71d3a32a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_20bc08f370 = True
    try:
        value_7 = local_t2p_l1097_e0f447ecb2_0
        value_8 = local_t2p_l1098_5d247c8d0c_1
        value_9 = local_t2p_l1102_f3c56e2d52_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1099_8ad209721c_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1100_f951e1fb31_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l1102_f3c56e2d52_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = unit_24be71d3a32a.fn____npm_cache_packages_e149b34141797f1bdf_6bbbf8f2cd(state, value_7, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5fe419a5e0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5fe419a5e0(state, local_t2p_l1275_9115866005_0, local_t2p_l1276_43936b19d9_1, local_t2p_l1277_94638e1996_2, local_t2p_l1278_68996767a6_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5fe419a5e0"
    if not _by_value:
        local_t2p_l1275_9115866005_0 = local_t2p_l1275_9115866005_0._value if not local_t2p_l1275_9115866005_0._state else local_t2p_l1275_9115866005_0.get()
        local_t2p_l1276_43936b19d9_1 = local_t2p_l1276_43936b19d9_1._value if not local_t2p_l1276_43936b19d9_1._state else local_t2p_l1276_43936b19d9_1.get()
        local_t2p_l1278_68996767a6_3 = local_t2p_l1278_68996767a6_3._value if not local_t2p_l1278_68996767a6_3._state else local_t2p_l1278_68996767a6_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5fe419a5e0, unit_001fbc40a058, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5fe419a5e0:
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_1 as unit_001fbc40a058
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5fe419a5e0 = True
    try:
        value_5 = local_t2p_l1278_68996767a6_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1275_9115866005_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1276_43936b19d9_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1278_68996767a6_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l1278_68996767a6_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_001fbc40a058.fn____npm_cache_packages_e149b34141797f1bdf_4d23f2e9dc(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bd0a2245da = False
def fn____npm_cache_packages_e149b34141797f1bdf_bd0a2245da(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bd0a2245da"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bd0a2245da, unit_cf0af30de88f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bd0a2245da:
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bd0a2245da = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c025ea91e1
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_50109c1ead = False
def fn____npm_cache_packages_e149b34141797f1bdf_50109c1ead(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_50109c1ead"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_50109c1ead, unit_cf0af30de88f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_50109c1ead:
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_50109c1ead = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_4f643ced57
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_754cab67e5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_754cab67e5(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_754cab67e5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_754cab67e5, unit_001fbc40a058
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_754cab67e5:
        from pcc_npm_zod.units.v4.core.checks_200a5b4b9e.functions import part_1 as unit_001fbc40a058
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_754cab67e5 = True
    try:
        value_1 = unit_001fbc40a058.fn____npm_cache_packages_e149b34141797f1bdf_d81a26b070(state)
        return value_1
        return None
    except _Return as returned:
        return returned.value
