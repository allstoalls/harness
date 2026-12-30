# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_immer._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_immer import _values as _storage
_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d6675240cb = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_d6675240cb(state, local_t2p_l130_57da4bd172_0, local_t2p_l131_8161343142_1, local_t2p_l132_5f21fb8a24_2, local_t2p_l133_93c8fd8dd5_3, local_t2p_l134_a802cd0be7_4, local_t2p_l135_096085a258_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_d6675240cb"
    if not _by_value:
        local_t2p_l133_93c8fd8dd5_3 = local_t2p_l133_93c8fd8dd5_3._value if not local_t2p_l133_93c8fd8dd5_3._state else local_t2p_l133_93c8fd8dd5_3.get()
        local_t2p_l134_a802cd0be7_4 = local_t2p_l134_a802cd0be7_4._value if not local_t2p_l134_a802cd0be7_4._state else local_t2p_l134_a802cd0be7_4.get()
        local_t2p_l135_096085a258_5 = local_t2p_l135_096085a258_5._value if not local_t2p_l135_096085a258_5._state else local_t2p_l135_096085a258_5.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d6675240cb, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9efdf695ef3d, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d6675240cb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_3 as unit_9efdf695ef3d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_d6675240cb = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "t", False, True)
        local_t2p_l136_ae846fa7aa_7 = value_7
        value_9 = local_t2p_l136_ae846fa7aa_7
        def value_10():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_e584770701(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_10()
            return _Function(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_e584770701, invoke, clone, state._function_code(unit_9efdf695ef3d.fn____npm_cache_packages_77ff974cddf37ce0f2_e584770701), (state, ))
        value_11 = value_10()
        value_12 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:3701", "getArchtype", 1.0, "", True, True, value_11, True)
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_14 = local_t2p_l133_93c8fd8dd5_3
        value_15 = _Cell(value_14)
        value_16 = _Vector([value_15], 1)
        local_t2p_l137_81d478ef98_16 = _Cell(value_16)
        value_18 = local_t2p_l137_81d478ef98_16
        value_19 = value_18
        value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_12, value_13, value_19, "getArchtype", True, True)
        value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_20, True)
        value_22 = local_t2p_l136_ae846fa7aa_7
        value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_22, True)
        value_24 = 2.0
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_24,))
        value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_23, value_25, True)
        value_27 = value_26
        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_27,))
        value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_28, True)
        if value_29:
            value_30 = local_t2p_l133_93c8fd8dd5_3
            local_t2p_l138_ca7e7b6362_30 = value_30
            value_32 = local_t2p_l138_ca7e7b6362_30
            value_33 = "set"
            value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
            value_35 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_32, value_34, True)
            local_t2p_l139_5521bc3a57_35 = value_35
            value_37 = local_t2p_l138_ca7e7b6362_30
            value_38 = local_t2p_l139_5521bc3a57_35
            value_39 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_37, value_38, True)
            local_t2p_l140_e536a2cffc_39 = value_39
            value_41 = local_t2p_l140_e536a2cffc_39
            value_42 = local_t2p_l138_ca7e7b6362_30
            value_43 = local_t2p_l139_5521bc3a57_35
            value_44 = local_t2p_l134_a802cd0be7_4
            value_45 = _Cell(value_44)
            value_46 = local_t2p_l135_096085a258_5
            value_47 = _Cell(value_46)
            value_48 = _Vector([value_45, value_47], 2)
            local_t2p_l141_870182163f_48 = _Cell(value_48)
            value_50 = local_t2p_l141_870182163f_48
            value_51 = value_50
            value_52 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_41, value_42, value_43, value_51, True)
            value_53 = value_52
        else:
            value_54 = local_t2p_l136_ae846fa7aa_7
            value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_54, True)
            value_56 = 3.0
            value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_56,))
            value_58 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_55, value_57, True)
            value_59 = value_58
            value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_59,))
            value_61 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_60, True)
            if value_61:
                value_62 = local_t2p_l133_93c8fd8dd5_3
                local_t2p_l142_7614050236_62 = value_62
                value_64 = local_t2p_l142_7614050236_62
                value_65 = "add"
                value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_65,))
                value_67 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_64, value_66, True)
                local_t2p_l143_6d81c35155_67 = value_67
                value_69 = local_t2p_l142_7614050236_62
                value_70 = local_t2p_l143_6d81c35155_67
                value_71 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_69, value_70, True)
                local_t2p_l144_afba9a0f90_71 = value_71
                value_73 = local_t2p_l144_afba9a0f90_71
                value_74 = local_t2p_l142_7614050236_62
                value_75 = local_t2p_l143_6d81c35155_67
                value_76 = local_t2p_l135_096085a258_5
                value_77 = _Cell(value_76)
                value_78 = _Vector([value_77], 1)
                local_t2p_l145_0cd52f4c23_78 = _Cell(value_78)
                value_80 = local_t2p_l145_0cd52f4c23_78
                value_81 = value_80
                value_82 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_73, value_74, value_75, value_81, True)
                value_83 = value_82
            else:
                value_84 = local_t2p_l133_93c8fd8dd5_3
                local_t2p_l146_e0c98ecf34_84 = value_84
                value_86 = local_t2p_l134_a802cd0be7_4
                local_t2p_l147_f90dc91665_86 = value_86
                value_88 = local_t2p_l135_096085a258_5
                local_t2p_l148_6d4368a803_88 = value_88
                value_90 = local_t2p_l146_e0c98ecf34_84
                value_91 = local_t2p_l147_f90dc91665_86
                value_92 = local_t2p_l148_6d4368a803_88
                value_93 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_90, value_91, value_92, True, True)
                value_94 = local_t2p_l148_6d4368a803_88
                value_95 = value_94
                value_96 = value_95
        value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_97
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c4cc03e3d2 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_c4cc03e3d2(state, local_t2p_l263_8a9df07565_0, local_t2p_l264_f5e4a8caf5_1, local_t2p_l265_b22032509d_2):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_c4cc03e3d2"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c4cc03e3d2, unit_73e301235121, unit_978244ecfe9e, unit_c3722fe670d9, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c4cc03e3d2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c4cc03e3d2 = True
    try:
        def value_4():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_4()
            return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365), (state, ))
        value_5 = value_4()
        value_6 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:1900", "die", 1.0, "", True, True, value_5, True)
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_8 = 2.0
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_8,))
        value_10 = _Cell(value_9)
        value_11 = _Vector([value_10], 1)
        local_t2p_l266_fee92970db_11 = _Cell(value_11)
        value_13 = local_t2p_l266_fee92970db_11
        value_14 = value_13
        value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_6, value_7, value_14, "die", True, True)
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6674d5c380 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_6674d5c380(state, local_t2p_l654_678a640f03_0, local_t2p_l655_353af15445_1, local_t2p_l656_cd98ff9fb5_2):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_6674d5c380"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6674d5c380, unit_232313f05355, unit_29c5323b51b8, unit_36bf0d881db7, unit_73e301235121, unit_76991e6ba1af, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_d3902b21be09, unit_d79bc5f7d0bd, unit_e12c1b0cf352, unit_e2be5241c219, unit_e3b8b841a18a, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6674d5c380:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_6 as unit_29c5323b51b8
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_5 as unit_36bf0d881db7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_0 as unit_d3902b21be09
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_a as unit_e12c1b0cf352
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_e as unit_e2be5241c219
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_8 as unit_e3b8b841a18a
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6674d5c380 = True
    try:
        value_4 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "proxyMap_", True, True)
        local_t2p_l657_7d4f4a1a81_4 = value_4
        value_6 = local_t2p_l657_7d4f4a1a81_4
        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_6, value_7, True)
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "prepareMapCopy", True, True)
        local_t2p_l658_63d3135f75_9 = value_9
        value_11 = local_t2p_l658_63d3135f75_9
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_12, True)
        value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "proxySet_", True, True)
        local_t2p_l659_baca5b472a_14 = value_14
        value_16 = local_t2p_l659_baca5b472a_14
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_16, value_17, True)
        value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "prepareSetCopy", True, True)
        local_t2p_l660_4f8a1c8e3f_19 = value_19
        value_21 = local_t2p_l660_4f8a1c8e3f_19
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_21, value_22, True)
        value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "assertUnrevoked", True, True)
        local_t2p_l661_e945fede9b_24 = value_24
        value_26 = local_t2p_l661_e945fede9b_24
        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_26, value_27, True)
        value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "DraftMap", True, True)
        local_t2p_l662_a458eb8ed8_29 = value_29
        value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "DraftSet", True, True)
        local_t2p_l663_97fcd78a94_31 = value_31
        value_33 = local_t2p_l657_7d4f4a1a81_4
        value_34 = local_t2p_l662_a458eb8ed8_29
        value_35 = _Cell(value_34)
        def value_36(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_e3b8b841a18a.fn____npm_cache_packages_77ff974cddf37ce0f2_9d1aacd80f(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_37 = capture0._value if not capture0._state else capture0.get()
                value_38 = _Cell(value_37)
                return value_36(value_38)
            return _Function(unit_e3b8b841a18a.fn____npm_cache_packages_77ff974cddf37ce0f2_9d1aacd80f, invoke, clone, state._function_code(unit_e3b8b841a18a.fn____npm_cache_packages_77ff974cddf37ce0f2_9d1aacd80f), (state, capture0,))
        value_39 = value_36(value_35)
        value_40 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "proxyMap_", 2.0, "", True, True, value_39, True)
        value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_33, value_40, True)
        value_42 = local_t2p_l658_63d3135f75_9
        def value_43():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_a4cb0ccb36(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_43()
            return _Function(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_a4cb0ccb36, invoke, clone, state._function_code(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_a4cb0ccb36), (state, ))
        value_44 = value_43()
        value_45 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "prepareMapCopy", 1.0, "", True, True, value_44, True)
        value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_42, value_45, True)
        value_47 = local_t2p_l659_baca5b472a_14
        value_48 = local_t2p_l663_97fcd78a94_31
        value_49 = _Cell(value_48)
        def value_50(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_baf53e4f60(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_51 = capture0._value if not capture0._state else capture0.get()
                value_52 = _Cell(value_51)
                return value_50(value_52)
            return _Function(unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_baf53e4f60, invoke, clone, state._function_code(unit_d3902b21be09.fn____npm_cache_packages_77ff974cddf37ce0f2_baf53e4f60), (state, capture0,))
        value_53 = value_50(value_49)
        value_54 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "proxySet_", 2.0, "", True, True, value_53, True)
        value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_47, value_54, True)
        value_56 = local_t2p_l660_4f8a1c8e3f_19
        def value_57():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_3f7556be42(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_57()
            return _Function(unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_3f7556be42, invoke, clone, state._function_code(unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_3f7556be42), (state, ))
        value_58 = value_57()
        value_59 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "prepareSetCopy", 1.0, "", True, True, value_58, True)
        value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_56, value_59, True)
        value_61 = local_t2p_l661_e945fede9b_24
        def value_62():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2ab9d91695(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_62()
            return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2ab9d91695, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_2ab9d91695), (state, ))
        value_63 = value_62()
        value_64 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "assertUnrevoked", 1.0, "", True, True, value_63, True)
        value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_61, value_64, True)
        value_66 = local_t2p_l662_a458eb8ed8_29
        value_67 = local_t2p_l658_63d3135f75_9
        value_68 = local_t2p_l661_e945fede9b_24
        value_69 = fn____npm_cache_packages_77ff974cddf37ce0f2_335b9f88b5(state, value_67, value_68, True)
        value_70 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_66, value_69, True)
        value_71 = local_t2p_l663_97fcd78a94_31
        value_72 = local_t2p_l660_4f8a1c8e3f_19
        value_73 = local_t2p_l661_e945fede9b_24
        value_74 = unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_5a432db50c(state, value_72, value_73, True)
        value_75 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_71, value_74, True)
        def value_76():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_e12c1b0cf352.fn____npm_cache_packages_77ff974cddf37ce0f2_84cae6f95b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_76()
            return _Function(unit_e12c1b0cf352.fn____npm_cache_packages_77ff974cddf37ce0f2_84cae6f95b, invoke, clone, state._function_code(unit_e12c1b0cf352.fn____npm_cache_packages_77ff974cddf37ce0f2_84cae6f95b), (state, ))
        value_77 = value_76()
        value_78 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:6783", "loadPlugin", 2.0, "", True, True, value_77, True)
        value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_80 = "MapSet"
        value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_80,))
        value_82 = _Cell(value_81)
        value_83 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l664_0e5f0726fa_83 = value_83
        value_85 = local_t2p_l664_0e5f0726fa_83
        value_86 = local_t2p_l657_7d4f4a1a81_4
        value_87 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_86, True)
        value_88 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_85, "proxyMap_", value_87, True)
        value_89 = local_t2p_l664_0e5f0726fa_83
        value_90 = local_t2p_l659_baca5b472a_14
        value_91 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_90, True)
        value_92 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_89, "proxySet_", value_91, True)
        value_93 = local_t2p_l664_0e5f0726fa_83
        value_94 = value_93
        value_95 = _Cell(value_94)
        value_96 = _Vector([value_82, value_95], 2)
        local_t2p_l665_f03452befc_96 = _Cell(value_96)
        value_98 = local_t2p_l665_f03452befc_96
        value_99 = value_98
        value_100 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_78, value_79, value_99, "loadPlugin", True, True)
        value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_101
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a612aa5442 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_a612aa5442(state, local_t2p_l764_cc48d4c60a_0, local_t2p_l765_375e29e749_1, local_t2p_l766_b9767ceb6a_2, local_t2p_l767_4e0b331f2b_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_a612aa5442"
    if not _by_value:
        local_t2p_l764_cc48d4c60a_0 = local_t2p_l764_cc48d4c60a_0._value if not local_t2p_l764_cc48d4c60a_0._state else local_t2p_l764_cc48d4c60a_0.get()
        local_t2p_l765_375e29e749_1 = local_t2p_l765_375e29e749_1._value if not local_t2p_l765_375e29e749_1._state else local_t2p_l765_375e29e749_1.get()
        local_t2p_l766_b9767ceb6a_2 = local_t2p_l766_b9767ceb6a_2._value if not local_t2p_l766_b9767ceb6a_2._state else local_t2p_l766_b9767ceb6a_2.get()
        local_t2p_l767_4e0b331f2b_3 = local_t2p_l767_4e0b331f2b_3._value if not local_t2p_l767_4e0b331f2b_3._state else local_t2p_l767_4e0b331f2b_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a612aa5442, unit_51fda80c043a, unit_609a8d483fcd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a612aa5442:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_c as unit_609a8d483fcd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_a612aa5442 = True
    try:
        value_5 = local_t2p_l767_4e0b331f2b_3
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l764_cc48d4c60a_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l765_375e29e749_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l766_b9767ceb6a_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l767_4e0b331f2b_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_609a8d483fcd.fn____npm_cache_packages_77ff974cddf37ce0f2_91dd9c2b38(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e13e12332e = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_e13e12332e(state, local_t2p_l801_04995216b3_0, local_t2p_l802_ff0ab0d4d6_1, local_t2p_l803_d977491218_2, local_t2p_l804_35ac0914a3_3, local_t2p_l805_7b21692dbc_4, local_t2p_l806_16615175a1_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_e13e12332e"
    if not _by_value:
        local_t2p_l801_04995216b3_0 = local_t2p_l801_04995216b3_0._value if not local_t2p_l801_04995216b3_0._state else local_t2p_l801_04995216b3_0.get()
        local_t2p_l802_ff0ab0d4d6_1 = local_t2p_l802_ff0ab0d4d6_1._value if not local_t2p_l802_ff0ab0d4d6_1._state else local_t2p_l802_ff0ab0d4d6_1.get()
        local_t2p_l806_16615175a1_5 = local_t2p_l806_16615175a1_5._value if not local_t2p_l806_16615175a1_5._state else local_t2p_l806_16615175a1_5.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e13e12332e, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e13e12332e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e13e12332e = True
    try:
        value_7 = local_t2p_l802_ff0ab0d4d6_1
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = local_t2p_l806_16615175a1_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l801_04995216b3_0
        value_12 = local_t2p_l806_16615175a1_5
        value_13 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_11, value_12, True)
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l801_04995216b3_0
        value_16 = _Cell(value_15)
        value_17 = _Vector([value_10, value_14, value_16], 3)
        local_t2p_l807_11a7516021_17 = _Cell(value_17)
        value_19 = local_t2p_l807_11a7516021_17
        value_20 = value_19
        value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_7, value_8, value_20, "iter", True, True)
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_22
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_17354b0594 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_17354b0594(state, local_t2p_l865_9958778c42_0, local_t2p_l866_cb98f1d38d_1, local_t2p_l867_d5f4830ac0_2, local_t2p_l868_2819ecb2dc_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_17354b0594"
    if not _by_value:
        local_t2p_l865_9958778c42_0 = local_t2p_l865_9958778c42_0._value if not local_t2p_l865_9958778c42_0._state else local_t2p_l865_9958778c42_0.get()
        local_t2p_l866_cb98f1d38d_1 = local_t2p_l866_cb98f1d38d_1._value if not local_t2p_l866_cb98f1d38d_1._state else local_t2p_l866_cb98f1d38d_1.get()
        local_t2p_l868_2819ecb2dc_3 = local_t2p_l868_2819ecb2dc_3._value if not local_t2p_l868_2819ecb2dc_3._state else local_t2p_l868_2819ecb2dc_3.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_17354b0594, unit_51fda80c043a, unit_e2be5241c219
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_17354b0594:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_e as unit_e2be5241c219
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_17354b0594 = True
    try:
        value_5 = local_t2p_l866_cb98f1d38d_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l868_2819ecb2dc_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l865_9958778c42_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l868_2819ecb2dc_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l868_2819ecb2dc_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_aac2773671(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c66d031a40 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_c66d031a40(state, local_t2p_l899_4fde799f57_0, local_t2p_l900_89fe1ccc52_1, local_t2p_l901_5009d65922_2, local_t2p_l902_a41dcfb6d4_3, local_t2p_l903_d57d2019b6_4, local_t2p_l904_e7b9d7ae21_5, local_t2p_l905_9650a0a178_6, local_t2p_l906_90092b2cc7_7, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_c66d031a40"
    if not _by_value:
        local_t2p_l899_4fde799f57_0 = local_t2p_l899_4fde799f57_0._value if not local_t2p_l899_4fde799f57_0._state else local_t2p_l899_4fde799f57_0.get()
        local_t2p_l900_89fe1ccc52_1 = local_t2p_l900_89fe1ccc52_1._value if not local_t2p_l900_89fe1ccc52_1._state else local_t2p_l900_89fe1ccc52_1.get()
        local_t2p_l901_5009d65922_2 = local_t2p_l901_5009d65922_2._value if not local_t2p_l901_5009d65922_2._state else local_t2p_l901_5009d65922_2.get()
        local_t2p_l902_a41dcfb6d4_3 = local_t2p_l902_a41dcfb6d4_3._value if not local_t2p_l902_a41dcfb6d4_3._state else local_t2p_l902_a41dcfb6d4_3.get()
        local_t2p_l903_d57d2019b6_4 = local_t2p_l903_d57d2019b6_4._value if not local_t2p_l903_d57d2019b6_4._state else local_t2p_l903_d57d2019b6_4.get()
        local_t2p_l904_e7b9d7ae21_5 = local_t2p_l904_e7b9d7ae21_5._value if not local_t2p_l904_e7b9d7ae21_5._state else local_t2p_l904_e7b9d7ae21_5.get()
        local_t2p_l906_90092b2cc7_7 = local_t2p_l906_90092b2cc7_7._value if not local_t2p_l906_90092b2cc7_7._state else local_t2p_l906_90092b2cc7_7.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c66d031a40, unit_51fda80c043a, unit_f240a93cc29d
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c66d031a40:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_2 as unit_f240a93cc29d
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c66d031a40 = True
    try:
        value_9 = local_t2p_l899_4fde799f57_0
        value_10 = local_t2p_l900_89fe1ccc52_1
        value_11 = local_t2p_l901_5009d65922_2
        value_12 = local_t2p_l902_a41dcfb6d4_3
        value_13 = local_t2p_l906_90092b2cc7_7
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l903_d57d2019b6_4
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l904_e7b9d7ae21_5
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l906_90092b2cc7_7
        value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 0.0, True)
        value_21 = local_t2p_l906_90092b2cc7_7
        value_22 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_21, 1.0, True)
        value_23 = unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_ce4eee361b(state, value_9, value_10, value_11, value_12, value_14, value_16, value_18, value_20, value_22, True)
        return value_23
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_db4b19a90d = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_db4b19a90d(state, local_t2p_l1187_2a81d63ded_0, local_t2p_l1188_6e0034f751_1, local_t2p_l1189_3bb59b895a_2, local_t2p_l1190_7168b3a1f4_3, local_t2p_l1191_f17017950f_4, local_t2p_l1192_c7aab0fa79_5, local_t2p_l1193_dbd913d0dd_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_db4b19a90d"
    if not _by_value:
        local_t2p_l1190_7168b3a1f4_3 = local_t2p_l1190_7168b3a1f4_3._value if not local_t2p_l1190_7168b3a1f4_3._state else local_t2p_l1190_7168b3a1f4_3.get()
        local_t2p_l1191_f17017950f_4 = local_t2p_l1191_f17017950f_4._value if not local_t2p_l1191_f17017950f_4._state else local_t2p_l1191_f17017950f_4.get()
        local_t2p_l1192_c7aab0fa79_5 = local_t2p_l1192_c7aab0fa79_5._value if not local_t2p_l1192_c7aab0fa79_5._state else local_t2p_l1192_c7aab0fa79_5.get()
        local_t2p_l1193_dbd913d0dd_6 = local_t2p_l1193_dbd913d0dd_6._value if not local_t2p_l1193_dbd913d0dd_6._state else local_t2p_l1193_dbd913d0dd_6.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_db4b19a90d, unit_014911dcc996, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c3722fe670d9, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_db4b19a90d:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_7 as unit_c3722fe670d9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_db4b19a90d = True
    try:
        value_8 = state.global____npm_cache_packages_77ff974cddf37ce0f2_c16c6dda3f
        value_8 = value_8._value if not value_8._state else value_8.get()
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "NODE_ENV", True)
        value_10 = "production"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_9, value_11, True)
        value_13 = not (value_12)
        value_14 = value_13
        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_14,))
        local_t2p_l1194_eb8a6869ea_15 = _Cell(value_15)
        while True:
            value_17 = True
            if not value_17:
                break
            try:
                value_18 = local_t2p_l1194_eb8a6869ea_15._value if not local_t2p_l1194_eb8a6869ea_15._state else local_t2p_l1194_eb8a6869ea_15.get()
                value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_18, True)
                if value_19:
                    value_20 = local_t2p_l1192_c7aab0fa79_5
                    value_21 = "length"
                    value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                    value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_20, value_22, True)
                    value_24 = not (value_23)
                    value_25 = value_24
                    value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_25,))
                    local_t2p_l1194_eb8a6869ea_15._value = value_26
                    local_t2p_l1194_eb8a6869ea_15._state = 0
                else:
                    raise _Break()
                value_27 = local_t2p_l1194_eb8a6869ea_15._value if not local_t2p_l1194_eb8a6869ea_15._state else local_t2p_l1194_eb8a6869ea_15.get()
                value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_27, True)
                if value_28:
                    value_29 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "isNaN", True, True)
                    value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_31 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "parseInt", True, True)
                    value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    value_33 = local_t2p_l1192_c7aab0fa79_5
                    value_34 = _Cell(value_33)
                    value_35 = _Vector([value_34], 1)
                    local_t2p_l1195_3eea0226e0_35 = _Cell(value_35)
                    value_37 = local_t2p_l1195_3eea0226e0_35
                    value_38 = value_37
                    value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_31, value_32, value_38, "parseInt", True, True)
                    value_40 = _Cell(value_39)
                    value_41 = _Vector([value_40], 1)
                    local_t2p_l1196_a0afc2fcaa_41 = _Cell(value_41)
                    value_43 = local_t2p_l1196_a0afc2fcaa_41
                    value_44 = value_43
                    value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_29, value_30, value_44, "isNaN", True, True)
                    local_t2p_l1194_eb8a6869ea_15._value = value_45
                    local_t2p_l1194_eb8a6869ea_15._state = 0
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
        value_46 = local_t2p_l1194_eb8a6869ea_15._value if not local_t2p_l1194_eb8a6869ea_15._state else local_t2p_l1194_eb8a6869ea_15.get()
        value_47 = value_46
        value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_47, True)
        if value_48:
            def value_49():
                def invoke(argument0, argument1, argument2, argument3):
                    return unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                def clone():
                    return value_49()
                return _Function(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365, invoke, clone, state._function_code(unit_c3722fe670d9.fn____npm_cache_packages_77ff974cddf37ce0f2_59eb871365), (state, ))
            value_50 = value_49()
            value_51 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:1900", "die", 1.0, "", True, True, value_50, True)
            value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_53 = 14.0
            value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_53,))
            value_55 = _Cell(value_54)
            value_56 = _Vector([value_55], 1)
            local_t2p_l1197_7d28133d04_56 = _Cell(value_56)
            value_58 = local_t2p_l1197_7d28133d04_56
            value_59 = value_58
            value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_51, value_52, value_59, "die", True, True)
        else:
            pass
        value_61 = state.global____npm_cache_packages_77ff974cddf37ce0f2_e85b3a9bbe
        value_61 = value_61._value if not value_61._state else value_61.get()
        value_62 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_61, "objectTraps", True)
        value_63 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_62, "set", True)
        local_t2p_l1198_5d4ea10ee2_63 = value_63
        value_65 = local_t2p_l1198_5d4ea10ee2_63
        value_66 = "call"
        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_66,))
        value_68 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_65, value_67, True)
        local_t2p_l1199_490996e109_68 = value_68
        value_70 = local_t2p_l1198_5d4ea10ee2_63
        value_71 = local_t2p_l1199_490996e109_68
        value_72 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_70, value_71, True)
        local_t2p_l1200_450631a926_72 = value_72
        value_74 = local_t2p_l1200_450631a926_72
        value_75 = local_t2p_l1198_5d4ea10ee2_63
        value_76 = local_t2p_l1199_490996e109_68
        value_77 = local_t2p_l1190_7168b3a1f4_3
        value_78 = _Cell(value_77)
        value_79 = local_t2p_l1191_f17017950f_4
        value_80 = 0.0
        value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_80,))
        value_82 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_79, value_81, True)
        value_83 = _Cell(value_82)
        value_84 = local_t2p_l1192_c7aab0fa79_5
        value_85 = _Cell(value_84)
        value_86 = local_t2p_l1193_dbd913d0dd_6
        value_87 = _Cell(value_86)
        value_88 = local_t2p_l1191_f17017950f_4
        value_89 = 0.0
        value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_89,))
        value_91 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_88, value_90, True)
        value_92 = _Cell(value_91)
        value_93 = _Vector([value_78, value_83, value_85, value_87, value_92], 5)
        local_t2p_l1201_bfcf2f5176_93 = _Cell(value_93)
        value_95 = local_t2p_l1201_bfcf2f5176_93
        value_96 = value_95
        value_97 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_74, value_75, value_76, value_96, True)
        value_98 = value_97
        return value_98
        value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_99
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7de31e3807 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_7de31e3807(state, local_t2p_l2504_d6031db121_0, local_t2p_l2505_1c3aa28386_1, local_t2p_l2506_34ed1a4d15_2, local_t2p_l2507_bb95c5d350_3, local_t2p_l2508_dd3d0ef52f_4, local_t2p_l2509_1ef07e09bb_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_7de31e3807"
    if not _by_value:
        local_t2p_l2505_1c3aa28386_1 = local_t2p_l2505_1c3aa28386_1._value if not local_t2p_l2505_1c3aa28386_1._state else local_t2p_l2505_1c3aa28386_1.get()
        local_t2p_l2506_34ed1a4d15_2 = local_t2p_l2506_34ed1a4d15_2._value if not local_t2p_l2506_34ed1a4d15_2._state else local_t2p_l2506_34ed1a4d15_2.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7de31e3807, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7de31e3807:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7de31e3807 = True
    try:
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "r", False, True)
        local_t2p_l2510_bf52f78d02_7 = value_7
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "value", False, True)
        local_t2p_l2511_967afc32c6_9 = value_9
        value_11 = local_t2p_l2510_bf52f78d02_7
        value_12 = local_t2p_l2506_34ed1a4d15_2
        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_12, True)
        local_t2p_l2512_7a89aa214d_13 = value_13
        value_15 = local_t2p_l2512_7a89aa214d_13
        value_16 = "next"
        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
        value_18 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_15, value_17, True)
        local_t2p_l2513_fb6ed2aafc_18 = value_18
        value_20 = local_t2p_l2512_7a89aa214d_13
        value_21 = local_t2p_l2513_fb6ed2aafc_18
        value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_20, value_21, True)
        local_t2p_l2514_d404c8bb22_22 = value_22
        value_24 = local_t2p_l2514_d404c8bb22_22
        value_25 = local_t2p_l2512_7a89aa214d_13
        value_26 = local_t2p_l2513_fb6ed2aafc_18
        value_27 = _Vector([], 0)
        local_t2p_l2515_c880718888_27 = _Cell(value_27)
        value_29 = local_t2p_l2515_c880718888_27
        value_30 = value_29
        value_31 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_24, value_25, value_26, value_30, True)
        value_32 = value_31
        value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_32, True)
        value_34 = local_t2p_l2510_bf52f78d02_7
        value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_34, True)
        value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_35, "done", True)
        value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_36, True)
        if value_37:
            value_38 = local_t2p_l2510_bf52f78d02_7
            value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_38, True)
            return value_39
        else:
            pass
        value_40 = local_t2p_l2511_967afc32c6_9
        value_41 = local_t2p_l2505_1c3aa28386_1
        local_t2p_l2516_1a41a36510_41 = value_41
        value_43 = local_t2p_l2516_1a41a36510_41
        value_44 = "get"
        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
        value_46 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_43, value_45, True)
        local_t2p_l2517_e2a291c2ea_46 = value_46
        value_48 = local_t2p_l2516_1a41a36510_41
        value_49 = local_t2p_l2517_e2a291c2ea_46
        value_50 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_48, value_49, True)
        local_t2p_l2518_949e473cf3_50 = value_50
        value_52 = local_t2p_l2518_949e473cf3_50
        value_53 = local_t2p_l2516_1a41a36510_41
        value_54 = local_t2p_l2517_e2a291c2ea_46
        value_55 = local_t2p_l2510_bf52f78d02_7
        value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_55, True)
        value_57 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_56, "value", True)
        value_58 = _Cell(value_57)
        value_59 = _Vector([value_58], 1)
        local_t2p_l2519_b42d282cda_59 = _Cell(value_59)
        value_61 = local_t2p_l2519_b42d282cda_59
        value_62 = value_61
        value_63 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_52, value_53, value_54, value_62, True)
        value_64 = value_63
        value_65 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_40, value_64, True)
        value_66 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l2520_16dbdfcc6a_66 = value_66
        value_68 = local_t2p_l2520_16dbdfcc6a_66
        value_69 = False
        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_69,))
        value_71 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_68, "done", value_70, True)
        value_72 = local_t2p_l2520_16dbdfcc6a_66
        value_73 = local_t2p_l2511_967afc32c6_9
        value_74 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_73, True)
        value_75 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_72, "value", value_74, True)
        value_76 = local_t2p_l2520_16dbdfcc6a_66
        value_77 = value_76
        return value_77
        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_78
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c924e2d87f = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_c924e2d87f(state, local_t2p_l2539_daa7cef0fa_0, local_t2p_l2540_b2f77fab54_1, local_t2p_l2541_83c3150047_2, local_t2p_l2542_315eb7567c_3, local_t2p_l2543_a58e259603_4, local_t2p_l2544_88d7b321d3_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_c924e2d87f"
    if not _by_value:
        local_t2p_l2539_daa7cef0fa_0 = local_t2p_l2539_daa7cef0fa_0._value if not local_t2p_l2539_daa7cef0fa_0._state else local_t2p_l2539_daa7cef0fa_0.get()
        local_t2p_l2540_b2f77fab54_1 = local_t2p_l2540_b2f77fab54_1._value if not local_t2p_l2540_b2f77fab54_1._state else local_t2p_l2540_b2f77fab54_1.get()
        local_t2p_l2541_83c3150047_2 = local_t2p_l2541_83c3150047_2._value if not local_t2p_l2541_83c3150047_2._state else local_t2p_l2541_83c3150047_2.get()
        local_t2p_l2542_315eb7567c_3 = local_t2p_l2542_315eb7567c_3._value if not local_t2p_l2542_315eb7567c_3._state else local_t2p_l2542_315eb7567c_3.get()
        local_t2p_l2543_a58e259603_4 = local_t2p_l2543_a58e259603_4._value if not local_t2p_l2543_a58e259603_4._state else local_t2p_l2543_a58e259603_4.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c924e2d87f, unit_36bf0d881db7
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c924e2d87f:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_5 as unit_36bf0d881db7
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_c924e2d87f = True
    try:
        value_7 = local_t2p_l2539_daa7cef0fa_0
        value_8 = local_t2p_l2540_b2f77fab54_1
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l2541_83c3150047_2
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l2543_a58e259603_4
        value_13 = local_t2p_l2542_315eb7567c_3
        value_14 = _Cell(value_13)
        value_15 = unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_1d6223a55c(state, value_7, value_9, value_11, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e26b3a5d79 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_e26b3a5d79(state, local_t2p_l2554_6908a723ec_0, local_t2p_l2555_01ba3e12d7_1, local_t2p_l2556_2afbeb431a_2, local_t2p_l2557_445ce459ce_3, local_t2p_l2558_a8d147778b_4, local_t2p_l2559_02f5992d46_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_e26b3a5d79"
    if not _by_value:
        local_t2p_l2554_6908a723ec_0 = local_t2p_l2554_6908a723ec_0._value if not local_t2p_l2554_6908a723ec_0._state else local_t2p_l2554_6908a723ec_0.get()
        local_t2p_l2555_01ba3e12d7_1 = local_t2p_l2555_01ba3e12d7_1._value if not local_t2p_l2555_01ba3e12d7_1._state else local_t2p_l2555_01ba3e12d7_1.get()
        local_t2p_l2556_2afbeb431a_2 = local_t2p_l2556_2afbeb431a_2._value if not local_t2p_l2556_2afbeb431a_2._state else local_t2p_l2556_2afbeb431a_2.get()
        local_t2p_l2557_445ce459ce_3 = local_t2p_l2557_445ce459ce_3._value if not local_t2p_l2557_445ce459ce_3._state else local_t2p_l2557_445ce459ce_3.get()
        local_t2p_l2559_02f5992d46_5 = local_t2p_l2559_02f5992d46_5._value if not local_t2p_l2559_02f5992d46_5._state else local_t2p_l2559_02f5992d46_5.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e26b3a5d79, unit_e2be5241c219
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e26b3a5d79:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_e as unit_e2be5241c219
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e26b3a5d79 = True
    try:
        value_7 = local_t2p_l2554_6908a723ec_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2555_01ba3e12d7_1
        value_10 = local_t2p_l2559_02f5992d46_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l2556_2afbeb431a_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l2557_445ce459ce_3
        value_15 = _Cell(value_14)
        value_16 = unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_342a4daa08(state, value_8, value_9, value_11, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_45db421095 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_45db421095(state, local_t2p_l2578_5d88f8a45d_0, local_t2p_l2579_b61526281f_1, local_t2p_l2580_19b44a1460_2, local_t2p_l2581_f154437e68_3, local_t2p_l2582_efe31122bf_4, local_t2p_l2583_dabd083a48_5, local_t2p_l2584_b154e8de5a_6, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_45db421095"
    if not _by_value:
        local_t2p_l2578_5d88f8a45d_0 = local_t2p_l2578_5d88f8a45d_0._value if not local_t2p_l2578_5d88f8a45d_0._state else local_t2p_l2578_5d88f8a45d_0.get()
        local_t2p_l2579_b61526281f_1 = local_t2p_l2579_b61526281f_1._value if not local_t2p_l2579_b61526281f_1._state else local_t2p_l2579_b61526281f_1.get()
        local_t2p_l2580_19b44a1460_2 = local_t2p_l2580_19b44a1460_2._value if not local_t2p_l2580_19b44a1460_2._state else local_t2p_l2580_19b44a1460_2.get()
        local_t2p_l2581_f154437e68_3 = local_t2p_l2581_f154437e68_3._value if not local_t2p_l2581_f154437e68_3._state else local_t2p_l2581_f154437e68_3.get()
        local_t2p_l2582_efe31122bf_4 = local_t2p_l2582_efe31122bf_4._value if not local_t2p_l2582_efe31122bf_4._state else local_t2p_l2582_efe31122bf_4.get()
        local_t2p_l2584_b154e8de5a_6 = local_t2p_l2584_b154e8de5a_6._value if not local_t2p_l2584_b154e8de5a_6._state else local_t2p_l2584_b154e8de5a_6.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_45db421095, unit_36bf0d881db7
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_45db421095:
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_5 as unit_36bf0d881db7
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_45db421095 = True
    try:
        value_8 = local_t2p_l2578_5d88f8a45d_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l2579_b61526281f_1
        value_11 = local_t2p_l2580_19b44a1460_2
        value_12 = local_t2p_l2584_b154e8de5a_6
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l2581_f154437e68_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l2582_efe31122bf_4
        value_17 = _Cell(value_16)
        value_18 = unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_20e569e08b(state, value_9, value_10, value_11, value_13, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_335b9f88b5 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_335b9f88b5(state, local_t2p_l2638_aeecc47dc1_0, local_t2p_l2639_5ac30c922b_1, _by_value=False):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_335b9f88b5"
    if not _by_value:
        local_t2p_l2638_aeecc47dc1_0 = local_t2p_l2638_aeecc47dc1_0._value if not local_t2p_l2638_aeecc47dc1_0._state else local_t2p_l2638_aeecc47dc1_0.get()
        local_t2p_l2639_5ac30c922b_1 = local_t2p_l2639_5ac30c922b_1._value if not local_t2p_l2639_5ac30c922b_1._state else local_t2p_l2639_5ac30c922b_1.get()
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_335b9f88b5, unit_014911dcc996, unit_29c5323b51b8, unit_36bf0d881db7, unit_51fda80c043a, unit_73e301235121, unit_76991e6ba1af, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_92e2750ee2ae, unit_96befe66df6e, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de913ad79b15, unit_e2be5241c219, unit_e3b8b841a18a, unit_f240a93cc29d, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_335b9f88b5:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_6 as unit_29c5323b51b8
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_5 as unit_36bf0d881db7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_4 as unit_76991e6ba1af
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_b as unit_92e2750ee2ae
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_9 as unit_96befe66df6e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_1 as unit_de913ad79b15
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_e as unit_e2be5241c219
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_8 as unit_e3b8b841a18a
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_2 as unit_f240a93cc29d
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_335b9f88b5 = True
    try:
        value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "DraftMap", False, True)
        local_t2p_l2640_114ba95d4a_3 = value_3
        value_5 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Map", True, True)
        local_t2p_l2641_2af6a898cf_5 = value_5
        value_7 = local_t2p_l2640_114ba95d4a_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2638_aeecc47dc1_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2639_5ac30c922b_1
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l2641_2af6a898cf_5
        value_14 = _Cell(value_13)
        def value_15(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5, argument6):
                return unit_e3b8b841a18a.fn____npm_cache_packages_77ff974cddf37ce0f2_96707b2c2b(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6))
            def clone():
                value_16 = capture0._value if not capture0._state else capture0.get()
                value_17 = _Cell(value_16)
                value_18 = capture1._value if not capture1._state else capture1.get()
                value_19 = _Cell(value_18)
                value_20 = capture2._value if not capture2._state else capture2.get()
                value_21 = _Cell(value_20)
                value_22 = capture3._value if not capture3._state else capture3.get()
                value_23 = _storage._copy_e18b50ad06c684(value_22, True)
                value_24 = _Cell(value_23)
                return value_15(value_17, value_19, value_21, value_24)
            return _Function(unit_e3b8b841a18a.fn____npm_cache_packages_77ff974cddf37ce0f2_96707b2c2b, invoke, clone, state._function_code(unit_e3b8b841a18a.fn____npm_cache_packages_77ff974cddf37ce0f2_96707b2c2b), (state, capture0, capture1, capture2, capture3,))
        value_25 = value_15(value_8, value_10, value_12, value_14)
        value_26 = local_t2p_l2641_2af6a898cf_5
        value_27 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSourceDerivedClassNew_8_ed5bc98dac(state, "DraftMap", value_25, value_26, True)
        local_t2p_l2642_8807389f7f_27 = value_27
        value_29 = local_t2p_l2642_8807389f7f_27
        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_29, "prototype", True)
        local_t2p_l2643_b630276fe1_30 = value_30
        value_32 = local_t2p_l2643_b630276fe1_30
        value_33 = local_t2p_l2640_114ba95d4a_3
        value_34 = _Cell(value_33)
        value_35 = local_t2p_l2638_aeecc47dc1_0
        value_36 = _Cell(value_35)
        value_37 = local_t2p_l2639_5ac30c922b_1
        value_38 = _Cell(value_37)
        value_39 = local_t2p_l2641_2af6a898cf_5
        value_40 = _Cell(value_39)
        def value_41(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5):
                return unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_f501cc94db(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
            def clone():
                value_42 = capture0._value if not capture0._state else capture0.get()
                value_43 = _Cell(value_42)
                value_44 = capture1._value if not capture1._state else capture1.get()
                value_45 = _Cell(value_44)
                value_46 = capture2._value if not capture2._state else capture2.get()
                value_47 = _Cell(value_46)
                value_48 = capture3._value if not capture3._state else capture3.get()
                value_49 = _storage._copy_e18b50ad06c684(value_48, True)
                value_50 = _Cell(value_49)
                return value_41(value_43, value_45, value_47, value_50)
            return _Function(unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_f501cc94db, invoke, clone, state._function_code(unit_36bf0d881db7.fn____npm_cache_packages_77ff974cddf37ce0f2_f501cc94db), (state, capture0, capture1, capture2, capture3,))
        value_51 = value_41(value_34, value_36, value_38, value_40)
        value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsFunctionNew_68592____12882e8dfb(state, "", value_51, True)
        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_54 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineAccessor_37359____c568f5ba71(state, value_32, "size", value_52, value_53, False, True)
        value_55 = local_t2p_l2643_b630276fe1_30
        value_56 = local_t2p_l2640_114ba95d4a_3
        value_57 = _Cell(value_56)
        value_58 = local_t2p_l2638_aeecc47dc1_0
        value_59 = _Cell(value_58)
        value_60 = local_t2p_l2639_5ac30c922b_1
        value_61 = _Cell(value_60)
        value_62 = local_t2p_l2641_2af6a898cf_5
        value_63 = _Cell(value_62)
        def value_64(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5):
                return unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_5822796871(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
            def clone():
                value_65 = capture0._value if not capture0._state else capture0.get()
                value_66 = _Cell(value_65)
                value_67 = capture1._value if not capture1._state else capture1.get()
                value_68 = _Cell(value_67)
                value_69 = capture2._value if not capture2._state else capture2.get()
                value_70 = _Cell(value_69)
                value_71 = capture3._value if not capture3._state else capture3.get()
                value_72 = _storage._copy_e18b50ad06c684(value_71, True)
                value_73 = _Cell(value_72)
                return value_64(value_66, value_68, value_70, value_73)
            return _Function(unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_5822796871, invoke, clone, state._function_code(unit_29c5323b51b8.fn____npm_cache_packages_77ff974cddf37ce0f2_5822796871), (state, capture0, capture1, capture2, capture3,))
        value_74 = value_64(value_57, value_59, value_61, value_63)
        value_75 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "has", 1.0, value_74, True)
        value_76 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_55, "has", value_75, True)
        value_77 = local_t2p_l2643_b630276fe1_30
        value_78 = local_t2p_l2640_114ba95d4a_3
        value_79 = _Cell(value_78)
        value_80 = local_t2p_l2638_aeecc47dc1_0
        value_81 = _Cell(value_80)
        value_82 = local_t2p_l2639_5ac30c922b_1
        value_83 = _Cell(value_82)
        value_84 = local_t2p_l2641_2af6a898cf_5
        value_85 = _Cell(value_84)
        def value_86(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5):
                return unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_a27711929e(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
            def clone():
                value_87 = capture0._value if not capture0._state else capture0.get()
                value_88 = _Cell(value_87)
                value_89 = capture1._value if not capture1._state else capture1.get()
                value_90 = _Cell(value_89)
                value_91 = capture2._value if not capture2._state else capture2.get()
                value_92 = _Cell(value_91)
                value_93 = capture3._value if not capture3._state else capture3.get()
                value_94 = _storage._copy_e18b50ad06c684(value_93, True)
                value_95 = _Cell(value_94)
                return value_86(value_88, value_90, value_92, value_95)
            return _Function(unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_a27711929e, invoke, clone, state._function_code(unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_a27711929e), (state, capture0, capture1, capture2, capture3,))
        value_96 = value_86(value_79, value_81, value_83, value_85)
        value_97 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "set", 2.0, value_96, True)
        value_98 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_77, "set", value_97, True)
        value_99 = local_t2p_l2643_b630276fe1_30
        value_100 = local_t2p_l2640_114ba95d4a_3
        value_101 = _Cell(value_100)
        value_102 = local_t2p_l2638_aeecc47dc1_0
        value_103 = _Cell(value_102)
        value_104 = local_t2p_l2639_5ac30c922b_1
        value_105 = _Cell(value_104)
        value_106 = local_t2p_l2641_2af6a898cf_5
        value_107 = _Cell(value_106)
        def value_108(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5):
                return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_b862c3f6a4(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
            def clone():
                value_109 = capture0._value if not capture0._state else capture0.get()
                value_110 = _Cell(value_109)
                value_111 = capture1._value if not capture1._state else capture1.get()
                value_112 = _Cell(value_111)
                value_113 = capture2._value if not capture2._state else capture2.get()
                value_114 = _Cell(value_113)
                value_115 = capture3._value if not capture3._state else capture3.get()
                value_116 = _storage._copy_e18b50ad06c684(value_115, True)
                value_117 = _Cell(value_116)
                return value_108(value_110, value_112, value_114, value_117)
            return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_b862c3f6a4, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_b862c3f6a4), (state, capture0, capture1, capture2, capture3,))
        value_118 = value_108(value_101, value_103, value_105, value_107)
        value_119 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "delete", 1.0, value_118, True)
        value_120 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_99, "delete", value_119, True)
        value_121 = local_t2p_l2643_b630276fe1_30
        value_122 = local_t2p_l2640_114ba95d4a_3
        value_123 = _Cell(value_122)
        value_124 = local_t2p_l2638_aeecc47dc1_0
        value_125 = _Cell(value_124)
        value_126 = local_t2p_l2639_5ac30c922b_1
        value_127 = _Cell(value_126)
        value_128 = local_t2p_l2641_2af6a898cf_5
        value_129 = _Cell(value_128)
        def value_130(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5):
                return unit_92e2750ee2ae.fn____npm_cache_packages_77ff974cddf37ce0f2_7be9dd88f3(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
            def clone():
                value_131 = capture0._value if not capture0._state else capture0.get()
                value_132 = _Cell(value_131)
                value_133 = capture1._value if not capture1._state else capture1.get()
                value_134 = _Cell(value_133)
                value_135 = capture2._value if not capture2._state else capture2.get()
                value_136 = _Cell(value_135)
                value_137 = capture3._value if not capture3._state else capture3.get()
                value_138 = _storage._copy_e18b50ad06c684(value_137, True)
                value_139 = _Cell(value_138)
                return value_130(value_132, value_134, value_136, value_139)
            return _Function(unit_92e2750ee2ae.fn____npm_cache_packages_77ff974cddf37ce0f2_7be9dd88f3, invoke, clone, state._function_code(unit_92e2750ee2ae.fn____npm_cache_packages_77ff974cddf37ce0f2_7be9dd88f3), (state, capture0, capture1, capture2, capture3,))
        value_140 = value_130(value_123, value_125, value_127, value_129)
        value_141 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "clear", 0.0, value_140, True)
        value_142 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_121, "clear", value_141, True)
        value_143 = local_t2p_l2643_b630276fe1_30
        value_144 = local_t2p_l2640_114ba95d4a_3
        value_145 = _Cell(value_144)
        value_146 = local_t2p_l2638_aeecc47dc1_0
        value_147 = _Cell(value_146)
        value_148 = local_t2p_l2639_5ac30c922b_1
        value_149 = _Cell(value_148)
        value_150 = local_t2p_l2641_2af6a898cf_5
        value_151 = _Cell(value_150)
        def value_152(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5):
                return unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_c8c342ccbd(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
            def clone():
                value_153 = capture0._value if not capture0._state else capture0.get()
                value_154 = _Cell(value_153)
                value_155 = capture1._value if not capture1._state else capture1.get()
                value_156 = _Cell(value_155)
                value_157 = capture2._value if not capture2._state else capture2.get()
                value_158 = _Cell(value_157)
                value_159 = capture3._value if not capture3._state else capture3.get()
                value_160 = _storage._copy_e18b50ad06c684(value_159, True)
                value_161 = _Cell(value_160)
                return value_152(value_154, value_156, value_158, value_161)
            return _Function(unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_c8c342ccbd, invoke, clone, state._function_code(unit_f240a93cc29d.fn____npm_cache_packages_77ff974cddf37ce0f2_c8c342ccbd), (state, capture0, capture1, capture2, capture3,))
        value_162 = value_152(value_145, value_147, value_149, value_151)
        value_163 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "forEach", 2.0, value_162, True)
        value_164 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_143, "forEach", value_163, True)
        value_165 = local_t2p_l2643_b630276fe1_30
        value_166 = local_t2p_l2640_114ba95d4a_3
        value_167 = _Cell(value_166)
        value_168 = local_t2p_l2638_aeecc47dc1_0
        value_169 = _Cell(value_168)
        value_170 = local_t2p_l2639_5ac30c922b_1
        value_171 = _Cell(value_170)
        value_172 = local_t2p_l2641_2af6a898cf_5
        value_173 = _Cell(value_172)
        def value_174(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5):
                return unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_ed817f73ee(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
            def clone():
                value_175 = capture0._value if not capture0._state else capture0.get()
                value_176 = _Cell(value_175)
                value_177 = capture1._value if not capture1._state else capture1.get()
                value_178 = _Cell(value_177)
                value_179 = capture2._value if not capture2._state else capture2.get()
                value_180 = _Cell(value_179)
                value_181 = capture3._value if not capture3._state else capture3.get()
                value_182 = _storage._copy_e18b50ad06c684(value_181, True)
                value_183 = _Cell(value_182)
                return value_174(value_176, value_178, value_180, value_183)
            return _Function(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_ed817f73ee, invoke, clone, state._function_code(unit_e2be5241c219.fn____npm_cache_packages_77ff974cddf37ce0f2_ed817f73ee), (state, capture0, capture1, capture2, capture3,))
        value_184 = value_174(value_167, value_169, value_171, value_173)
        value_185 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "get", 1.0, value_184, True)
        value_186 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_165, "get", value_185, True)
        value_187 = local_t2p_l2643_b630276fe1_30
        value_188 = local_t2p_l2640_114ba95d4a_3
        value_189 = _Cell(value_188)
        value_190 = local_t2p_l2638_aeecc47dc1_0
        value_191 = _Cell(value_190)
        value_192 = local_t2p_l2639_5ac30c922b_1
        value_193 = _Cell(value_192)
        value_194 = local_t2p_l2641_2af6a898cf_5
        value_195 = _Cell(value_194)
        def value_196(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5):
                return unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_4f2c0f2cf1(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
            def clone():
                value_197 = capture0._value if not capture0._state else capture0.get()
                value_198 = _Cell(value_197)
                value_199 = capture1._value if not capture1._state else capture1.get()
                value_200 = _Cell(value_199)
                value_201 = capture2._value if not capture2._state else capture2.get()
                value_202 = _Cell(value_201)
                value_203 = capture3._value if not capture3._state else capture3.get()
                value_204 = _storage._copy_e18b50ad06c684(value_203, True)
                value_205 = _Cell(value_204)
                return value_196(value_198, value_200, value_202, value_205)
            return _Function(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_4f2c0f2cf1, invoke, clone, state._function_code(unit_76991e6ba1af.fn____npm_cache_packages_77ff974cddf37ce0f2_4f2c0f2cf1), (state, capture0, capture1, capture2, capture3,))
        value_206 = value_196(value_189, value_191, value_193, value_195)
        value_207 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "keys", 0.0, value_206, True)
        value_208 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_187, "keys", value_207, True)
        value_209 = local_t2p_l2643_b630276fe1_30
        value_210 = local_t2p_l2640_114ba95d4a_3
        value_211 = _Cell(value_210)
        value_212 = local_t2p_l2638_aeecc47dc1_0
        value_213 = _Cell(value_212)
        value_214 = local_t2p_l2639_5ac30c922b_1
        value_215 = _Cell(value_214)
        value_216 = local_t2p_l2641_2af6a898cf_5
        value_217 = _Cell(value_216)
        def value_218(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5):
                return fn____npm_cache_packages_77ff974cddf37ce0f2_c924e2d87f(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
            def clone():
                value_219 = capture0._value if not capture0._state else capture0.get()
                value_220 = _Cell(value_219)
                value_221 = capture1._value if not capture1._state else capture1.get()
                value_222 = _Cell(value_221)
                value_223 = capture2._value if not capture2._state else capture2.get()
                value_224 = _Cell(value_223)
                value_225 = capture3._value if not capture3._state else capture3.get()
                value_226 = _storage._copy_e18b50ad06c684(value_225, True)
                value_227 = _Cell(value_226)
                return value_218(value_220, value_222, value_224, value_227)
            return _Function(fn____npm_cache_packages_77ff974cddf37ce0f2_c924e2d87f, invoke, clone, state._function_code(fn____npm_cache_packages_77ff974cddf37ce0f2_c924e2d87f), (state, capture0, capture1, capture2, capture3,))
        value_228 = value_218(value_211, value_213, value_215, value_217)
        value_229 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "values", 0.0, value_228, True)
        value_230 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_209, "values", value_229, True)
        value_231 = local_t2p_l2643_b630276fe1_30
        value_232 = local_t2p_l2640_114ba95d4a_3
        value_233 = _Cell(value_232)
        value_234 = local_t2p_l2638_aeecc47dc1_0
        value_235 = _Cell(value_234)
        value_236 = local_t2p_l2639_5ac30c922b_1
        value_237 = _Cell(value_236)
        value_238 = local_t2p_l2641_2af6a898cf_5
        value_239 = _Cell(value_238)
        def value_240(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5):
                return unit_92e2750ee2ae.fn____npm_cache_packages_77ff974cddf37ce0f2_984fcd168c(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
            def clone():
                value_241 = capture0._value if not capture0._state else capture0.get()
                value_242 = _Cell(value_241)
                value_243 = capture1._value if not capture1._state else capture1.get()
                value_244 = _Cell(value_243)
                value_245 = capture2._value if not capture2._state else capture2.get()
                value_246 = _Cell(value_245)
                value_247 = capture3._value if not capture3._state else capture3.get()
                value_248 = _storage._copy_e18b50ad06c684(value_247, True)
                value_249 = _Cell(value_248)
                return value_240(value_242, value_244, value_246, value_249)
            return _Function(unit_92e2750ee2ae.fn____npm_cache_packages_77ff974cddf37ce0f2_984fcd168c, invoke, clone, state._function_code(unit_92e2750ee2ae.fn____npm_cache_packages_77ff974cddf37ce0f2_984fcd168c), (state, capture0, capture1, capture2, capture3,))
        value_250 = value_240(value_233, value_235, value_237, value_239)
        value_251 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "entries", 0.0, value_250, True)
        value_252 = unit_73e301235121.fn_t2p_rt_core_ts_jsDefineMethod_37115____236b276657(state, value_231, "entries", value_251, True)
        value_253 = local_t2p_l2643_b630276fe1_30
        value_254 = state.global____npm_cache_packages_77ff974cddf37ce0f2_978b8cd868
        value_254 = value_254._value if not value_254._state else value_254.get()
        value_255 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_254, "DRAFT_STATE", True)
        value_256 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Symbol", True, True)
        value_257 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_256, "iterator", True)
        value_258 = value_257
        value_259 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsToOwnKey_126605____a31bdbe7e5(state, value_258, True)
        value_260 = local_t2p_l2640_114ba95d4a_3
        value_261 = _Cell(value_260)
        value_262 = local_t2p_l2638_aeecc47dc1_0
        value_263 = _Cell(value_262)
        value_264 = local_t2p_l2639_5ac30c922b_1
        value_265 = _Cell(value_264)
        value_266 = local_t2p_l2641_2af6a898cf_5
        value_267 = _Cell(value_266)
        def value_268(capture0, capture1, capture2, capture3):
            def invoke(argument4, argument5):
                return unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_f3ed0471ca(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5))
            def clone():
                value_269 = capture0._value if not capture0._state else capture0.get()
                value_270 = _Cell(value_269)
                value_271 = capture1._value if not capture1._state else capture1.get()
                value_272 = _Cell(value_271)
                value_273 = capture2._value if not capture2._state else capture2.get()
                value_274 = _Cell(value_273)
                value_275 = capture3._value if not capture3._state else capture3.get()
                value_276 = _storage._copy_e18b50ad06c684(value_275, True)
                value_277 = _Cell(value_276)
                return value_268(value_270, value_272, value_274, value_277)
            return _Function(unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_f3ed0471ca, invoke, clone, state._function_code(unit_96befe66df6e.fn____npm_cache_packages_77ff974cddf37ce0f2_f3ed0471ca), (state, capture0, capture1, capture2, capture3,))
        value_278 = value_268(value_261, value_263, value_265, value_267)
        value_279 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsSourceFunction_68971____069bac88eb(state, "", 0.0, value_278, True)
        value_280 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsDefineComputedClassMeth_563cdbcff3(state, value_253, value_259, value_279, "method", True)
        value_281 = local_t2p_l2640_114ba95d4a_3
        value_282 = local_t2p_l2642_8807389f7f_27
        value_283 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_281, value_282, True)
        value_284 = local_t2p_l2642_8807389f7f_27
        value_285 = value_284
        return value_285
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6d7cabe4b4 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_6d7cabe4b4(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_6d7cabe4b4"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6d7cabe4b4, unit_73e301235121, unit_e12c1b0cf352
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6d7cabe4b4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_a as unit_e12c1b0cf352
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_6d7cabe4b4 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_e12c1b0cf352.fn____npm_cache_packages_77ff974cddf37ce0f2_1e61680eef(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_e12c1b0cf352.fn____npm_cache_packages_77ff974cddf37ce0f2_1e61680eef, invoke, clone, state._function_code(unit_e12c1b0cf352.fn____npm_cache_packages_77ff974cddf37ce0f2_1e61680eef), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:5906", "freeze", 1.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e6c0e29a8c = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_e6c0e29a8c(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_e6c0e29a8c"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e6c0e29a8c, unit_73e301235121, unit_de913ad79b15
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e6c0e29a8c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_immer.units.dist.immer_de4d652390.functions import part_1 as unit_de913ad79b15
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_e6c0e29a8c = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_3186939696(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_3186939696, invoke, clone, state._function_code(unit_de913ad79b15.fn____npm_cache_packages_77ff974cddf37ce0f2_3186939696), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_77ff974cddf37ce0f28ebf3d80cde63ead56357d81f2962cbbb78e462b5dc32036b01b9b9d397795a625064e2c5d8e4551ae6a4d91810cf2480956efab38e56f_package_dist_immer_mjs:3295", "original", 1.0, "", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7103466cc8 = False
def fn____npm_cache_packages_77ff974cddf37ce0f2_7103466cc8(state):
    "Generated function: fn____npm_cache_packages_77ff974cddf37ce0f2_7103466cc8"
    global _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7103466cc8, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7103466cc8:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_77ff974cddf37ce0f2_7103466cc8 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleVarCell_5723____00f4678e59(state, "objectTraps", True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
