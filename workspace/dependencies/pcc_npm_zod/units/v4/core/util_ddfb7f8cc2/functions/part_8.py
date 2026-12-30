# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_6e74cca7c8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6e74cca7c8(state, local_t2p_l75_8904cfc5f1_0, local_t2p_l76_7abea40ec6_1, local_t2p_l77_93acd82ba8_2, local_t2p_l78_74f2c69a00_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6e74cca7c8"
    if not _by_value:
        local_t2p_l78_74f2c69a00_3 = local_t2p_l78_74f2c69a00_3._value if not local_t2p_l78_74f2c69a00_3._state else local_t2p_l78_74f2c69a00_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6e74cca7c8, unit_27fa1200fdb8, unit_73e301235121, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6e74cca7c8:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6e74cca7c8 = True
    try:
        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_64bb8b1048
        value_5 = value_5._value if not value_5._state else value_5.get()
        value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_5, "Cached", True)
        value_7 = local_t2p_l78_74f2c69a00_3
        value_8 = _Cell(value_7)
        value_9 = _Vector([value_8], 1)
        local_t2p_l79_e582939d8a_9 = _Cell(value_9)
        value_11 = local_t2p_l79_e582939d8a_9
        value_12 = value_11
        value_13 = unit_73e301235121.fn_t2p_rt_core_ts_jsConstruct_93262____3fd04064d5(state, value_6, value_12, True)
        return value_13
        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7ae77a790b = False
def fn____npm_cache_packages_e149b34141797f1bdf_7ae77a790b(state, local_t2p_l247_8ba40fafca_0, local_t2p_l248_babe08786a_1, local_t2p_l249_fdaedc4341_2, local_t2p_l250_56655f14ae_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7ae77a790b"
    if not _by_value:
        local_t2p_l250_56655f14ae_3 = local_t2p_l250_56655f14ae_3._value if not local_t2p_l250_56655f14ae_3._state else local_t2p_l250_56655f14ae_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7ae77a790b, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7ae77a790b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7ae77a790b = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "mergedDescriptors", False, True)
        local_t2p_l251_ee109d0e5e_5 = value_5
        value_7 = local_t2p_l251_ee109d0e5e_5
        value_8 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l252_8ef0626be3_8 = value_8
        value_10 = local_t2p_l252_8ef0626be3_8
        value_11 = value_10
        value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_7, value_11, True)
        value_13 = local_t2p_l250_56655f14ae_3
        value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_13, True)
        local_t2p_l253_976a7ba71d_14 = value_14
        value_16 = local_t2p_l253_976a7ba71d_14
        value_17 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_16, 0.0, True)
        local_t2p_l254_9eb1c5a67d_17 = value_17
        value_19 = None
        try:
            try:
                while True:
                    value_21 = local_t2p_l254_9eb1c5a67d_17
                    value_22 = value_21 >= 0.0
                    value_23 = value_22
                    if not value_23:
                        break
                    try:
                        def value_24():
                            nonlocal local_t2p_l250_56655f14ae_3, local_t2p_l254_9eb1c5a67d_17
                            value_25 = local_t2p_l253_976a7ba71d_14
                            value_26 = local_t2p_l254_9eb1c5a67d_17
                            value_27 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_25, value_26, True)
                            local_t2p_l255_f3b5395029_27 = value_27
                            value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "descriptors", False, True)
                            local_t2p_l256_f6bd75e590_29 = value_29
                            value_31 = local_t2p_l256_f6bd75e590_29
                            value_32 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                            local_t2p_l257_5f50f1db47_32 = value_32
                            value_34 = local_t2p_l257_5f50f1db47_32
                            value_35 = "getOwnPropertyDescriptors"
                            value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
                            value_37 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_34, value_36, True)
                            local_t2p_l258_e93f55970c_37 = value_37
                            value_39 = local_t2p_l257_5f50f1db47_32
                            value_40 = local_t2p_l258_e93f55970c_37
                            value_41 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_39, value_40, True)
                            local_t2p_l259_a965fa378c_41 = value_41
                            value_43 = local_t2p_l259_a965fa378c_41
                            value_44 = local_t2p_l257_5f50f1db47_32
                            value_45 = local_t2p_l258_e93f55970c_37
                            value_46 = local_t2p_l255_f3b5395029_27
                            value_47 = _Cell(value_46)
                            value_48 = _Vector([value_47], 1)
                            local_t2p_l260_14554628c3_48 = _Cell(value_48)
                            value_50 = local_t2p_l260_14554628c3_48
                            value_51 = value_50
                            value_52 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_43, value_44, value_45, value_51, True)
                            value_53 = value_52
                            value_54 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_31, value_53, True)
                            value_55 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
                            local_t2p_l261_2cf8e99793_55 = value_55
                            value_57 = local_t2p_l261_2cf8e99793_55
                            value_58 = "assign"
                            value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_58,))
                            value_60 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_57, value_59, True)
                            local_t2p_l262_1a84a42345_60 = value_60
                            value_62 = local_t2p_l261_2cf8e99793_55
                            value_63 = local_t2p_l262_1a84a42345_60
                            value_64 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_62, value_63, True)
                            local_t2p_l263_8a9df07565_64 = value_64
                            value_66 = local_t2p_l263_8a9df07565_64
                            value_67 = local_t2p_l261_2cf8e99793_55
                            value_68 = local_t2p_l262_1a84a42345_60
                            value_69 = local_t2p_l251_ee109d0e5e_5
                            value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_69, True)
                            value_71 = _Cell(value_70)
                            value_72 = local_t2p_l256_f6bd75e590_29
                            value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_72, True)
                            value_74 = _Cell(value_73)
                            value_75 = _Vector([value_71, value_74], 2)
                            local_t2p_l264_f5e4a8caf5_75 = _Cell(value_75)
                            value_77 = local_t2p_l264_f5e4a8caf5_75
                            value_78 = value_77
                            value_79 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_66, value_67, value_68, value_78, True)
                            value_80 = value_79
                        value_24()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_81():
                            nonlocal local_t2p_l250_56655f14ae_3, local_t2p_l254_9eb1c5a67d_17
                            value_82 = local_t2p_l253_976a7ba71d_14
                            value_83 = local_t2p_l254_9eb1c5a67d_17
                            value_84 = value_83 + 1.0
                            value_85 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_82, value_84, True)
                            local_t2p_l254_9eb1c5a67d_17 = value_85
                        value_81()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_20:
                if value_20.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l265_b22032509d_85 = _Cell(value_20.value)
                    value_87 = None
                    try:
                        try:
                            def value_89():
                                nonlocal local_t2p_l250_56655f14ae_3, local_t2p_l254_9eb1c5a67d_17
                                value_90 = local_t2p_l253_976a7ba71d_14
                                value_91 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_90, True)
                            value_89()
                        except _Thrown as value_88:
                            if value_88.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l266_fee92970db_91 = _Cell(value_88.value)
                            else:
                                raise
                    except BaseException as value_88:
                        value_87 = value_88
                    if not isinstance(value_87, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_87):
                                pass
                        except BaseException as value_88:
                            value_87 = value_88
                    if value_87 is not None:
                        raise value_87
                    value_93 = local_t2p_l265_b22032509d_85._value if not local_t2p_l265_b22032509d_85._state else local_t2p_l265_b22032509d_85.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_93, True)
                else:
                    raise
        except BaseException as value_20:
            value_19 = value_20
        if not isinstance(value_19, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_19):
                    value_94 = local_t2p_l253_976a7ba71d_14
                    value_95 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_94, True)
            except BaseException as value_20:
                value_19 = value_20
        if value_19 is not None:
            raise value_19
        value_96 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l267_652bd99482_96 = value_96
        value_98 = local_t2p_l267_652bd99482_96
        value_99 = "defineProperties"
        value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_99,))
        value_101 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_98, value_100, True)
        local_t2p_l268_7121389634_101 = value_101
        value_103 = local_t2p_l267_652bd99482_96
        value_104 = local_t2p_l268_7121389634_101
        value_105 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_103, value_104, True)
        local_t2p_l269_2fffba3d24_105 = value_105
        value_107 = local_t2p_l269_2fffba3d24_105
        value_108 = local_t2p_l267_652bd99482_96
        value_109 = local_t2p_l268_7121389634_101
        value_110 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l270_e75ef8568a_110 = value_110
        value_112 = local_t2p_l270_e75ef8568a_110
        value_113 = value_112
        value_114 = _Cell(value_113)
        value_115 = local_t2p_l251_ee109d0e5e_5
        value_116 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_115, True)
        value_117 = _Cell(value_116)
        value_118 = _Vector([value_114, value_117], 2)
        local_t2p_l271_bf8de92c10_118 = _Cell(value_118)
        value_120 = local_t2p_l271_bf8de92c10_118
        value_121 = value_120
        value_122 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_107, value_108, value_109, value_121, True)
        value_123 = value_122
        raise _Return(value_123)
        value_124 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_124)
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3f0d3d0dd4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3f0d3d0dd4(state, local_t2p_l409_9f61996219_0, local_t2p_l410_988862de5b_1, local_t2p_l411_d1da75cbbd_2, local_t2p_l412_d6f2a82f83_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3f0d3d0dd4"
    if not _by_value:
        local_t2p_l412_d6f2a82f83_3 = local_t2p_l412_d6f2a82f83_3._value if not local_t2p_l412_d6f2a82f83_3._state else local_t2p_l412_d6f2a82f83_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3f0d3d0dd4, unit_51fda80c043a, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_e6652cdee45c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3f0d3d0dd4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3f0d3d0dd4 = True
    try:
        value_5 = local_t2p_l412_d6f2a82f83_3
        local_t2p_l413_db0194291d_5 = value_5
        value_7 = local_t2p_l413_db0194291d_5
        value_8 = "replace"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l414_2e85eb511f_10 = value_10
        value_12 = local_t2p_l413_db0194291d_5
        value_13 = local_t2p_l414_2e85eb511f_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l415_301f0c8f2d_14 = value_14
        value_16 = local_t2p_l415_301f0c8f2d_14
        value_17 = local_t2p_l413_db0194291d_5
        value_18 = local_t2p_l414_2e85eb511f_10
        value_19 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/[.*+?^${}()|[\\]\\\\]/g", True)
        value_20 = _Cell(value_19)
        value_21 = "\\$&"
        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
        value_23 = _Cell(value_22)
        value_24 = _Vector([value_20, value_23], 2)
        local_t2p_l416_80449e707c_24 = _Cell(value_24)
        value_26 = local_t2p_l416_80449e707c_24
        value_27 = value_26
        value_28 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_27, True)
        value_29 = value_28
        return value_29
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_30
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1866c9c930 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1866c9c930(state, local_t2p_l1329_27b9b079a7_0, local_t2p_l1330_c9453930cf_1, local_t2p_l1331_4485f46601_2, local_t2p_l1332_d3a753b02b_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1866c9c930"
    if not _by_value:
        local_t2p_l1329_27b9b079a7_0 = local_t2p_l1329_27b9b079a7_0._value if not local_t2p_l1329_27b9b079a7_0._state else local_t2p_l1329_27b9b079a7_0.get()
        local_t2p_l1330_c9453930cf_1 = local_t2p_l1330_c9453930cf_1._value if not local_t2p_l1330_c9453930cf_1._state else local_t2p_l1330_c9453930cf_1.get()
        local_t2p_l1332_d3a753b02b_3 = local_t2p_l1332_d3a753b02b_3._value if not local_t2p_l1332_d3a753b02b_3._state else local_t2p_l1332_d3a753b02b_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1866c9c930, unit_51fda80c043a, unit_a6ebd21cccb4
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1866c9c930:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_3 as unit_a6ebd21cccb4
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1866c9c930 = True
    try:
        value_5 = local_t2p_l1330_c9453930cf_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1332_d3a753b02b_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1329_27b9b079a7_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1332_d3a753b02b_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_645f9c97a5(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cad842aa6b = False
def fn____npm_cache_packages_e149b34141797f1bdf_cad842aa6b(state, local_t2p_l1394_5457be2611_0, local_t2p_l1395_1bd7a035ca_1, local_t2p_l1396_0bf571c5f2_2, local_t2p_l1397_5bbd5d7212_3, local_t2p_l1398_3ea74f2555_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cad842aa6b"
    if not _by_value:
        local_t2p_l1397_5bbd5d7212_3 = local_t2p_l1397_5bbd5d7212_3._value if not local_t2p_l1397_5bbd5d7212_3._state else local_t2p_l1397_5bbd5d7212_3.get()
        local_t2p_l1398_3ea74f2555_4 = local_t2p_l1398_3ea74f2555_4._value if not local_t2p_l1398_3ea74f2555_4._state else local_t2p_l1398_3ea74f2555_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cad842aa6b, unit_3d0c4d3b503e, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cad842aa6b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cad842aa6b = True
    try:
        value_6 = local_t2p_l1397_5bbd5d7212_3
        local_t2p_l1399_366d1f1bdd_6 = value_6
        value_8 = local_t2p_l1399_366d1f1bdd_6
        value_9 = value_8.tag
        value_10 = value_9 == 0
        value_11 = value_10
        if not value_10:
            value_12 = local_t2p_l1399_366d1f1bdd_6
            value_13 = value_12.tag
            value_14 = value_13 == 1
            value_11 = value_14
        if value_11:
            value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_15 = value_16
        else:
            value_17 = local_t2p_l1399_366d1f1bdd_6
            value_18 = local_t2p_l1398_3ea74f2555_4
            value_19 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_17, value_18, True)
            value_15 = value_19
        value_20 = value_15
        return value_20
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8c68f0a542 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8c68f0a542(state, local_t2p_l1499_42784488eb_0, local_t2p_l1500_256fbf4309_1, local_t2p_l1501_29f929da22_2, local_t2p_l1502_4282b984c5_3, local_t2p_l1503_c15165fe78_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8c68f0a542"
    if not _by_value:
        local_t2p_l1499_42784488eb_0 = local_t2p_l1499_42784488eb_0._value if not local_t2p_l1499_42784488eb_0._state else local_t2p_l1499_42784488eb_0.get()
        local_t2p_l1500_256fbf4309_1 = local_t2p_l1500_256fbf4309_1._value if not local_t2p_l1500_256fbf4309_1._state else local_t2p_l1500_256fbf4309_1.get()
        local_t2p_l1501_29f929da22_2 = local_t2p_l1501_29f929da22_2._value if not local_t2p_l1501_29f929da22_2._state else local_t2p_l1501_29f929da22_2.get()
        local_t2p_l1503_c15165fe78_4 = local_t2p_l1503_c15165fe78_4._value if not local_t2p_l1503_c15165fe78_4._state else local_t2p_l1503_c15165fe78_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8c68f0a542, unit_a4969f2b5aad
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8c68f0a542:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_f as unit_a4969f2b5aad
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8c68f0a542 = True
    try:
        value_6 = local_t2p_l1499_42784488eb_0
        value_7 = local_t2p_l1503_c15165fe78_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1500_256fbf4309_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1501_29f929da22_2
        value_12 = _Cell(value_11)
        value_13 = unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_4e8007f9c6(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_49217e8d57 = False
def fn____npm_cache_packages_e149b34141797f1bdf_49217e8d57(state, local_t2p_l1669_9d7e7266e5_0, local_t2p_l1670_d1f716a6cc_1, local_t2p_l1671_6371ac42f6_2, local_t2p_l1672_81284dc594_3, local_t2p_l1673_422f307572_4, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_49217e8d57"
    if not _by_value:
        local_t2p_l1669_9d7e7266e5_0 = local_t2p_l1669_9d7e7266e5_0._value if not local_t2p_l1669_9d7e7266e5_0._state else local_t2p_l1669_9d7e7266e5_0.get()
        local_t2p_l1670_d1f716a6cc_1 = local_t2p_l1670_d1f716a6cc_1._value if not local_t2p_l1670_d1f716a6cc_1._state else local_t2p_l1670_d1f716a6cc_1.get()
        local_t2p_l1671_6371ac42f6_2 = local_t2p_l1671_6371ac42f6_2._value if not local_t2p_l1671_6371ac42f6_2._state else local_t2p_l1671_6371ac42f6_2.get()
        local_t2p_l1673_422f307572_4 = local_t2p_l1673_422f307572_4._value if not local_t2p_l1673_422f307572_4._state else local_t2p_l1673_422f307572_4.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_49217e8d57, unit_51fda80c043a, unit_d0e6c0871e2b
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_49217e8d57:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_d as unit_d0e6c0871e2b
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_49217e8d57 = True
    try:
        value_6 = local_t2p_l1669_9d7e7266e5_0
        value_7 = local_t2p_l1673_422f307572_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1670_d1f716a6cc_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l1671_6371ac42f6_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l1673_422f307572_4
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 0.0, True)
        value_15 = unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_8c528b754e(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_38165026b8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_38165026b8(state, local_t2p_l1859_4515f94886_0, local_t2p_l1860_88df748d5e_1, local_t2p_l1861_7f3083a11d_2, local_t2p_l1862_6ea945241b_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_38165026b8"
    if not _by_value:
        local_t2p_l1859_4515f94886_0 = local_t2p_l1859_4515f94886_0._value if not local_t2p_l1859_4515f94886_0._state else local_t2p_l1859_4515f94886_0.get()
        local_t2p_l1860_88df748d5e_1 = local_t2p_l1860_88df748d5e_1._value if not local_t2p_l1860_88df748d5e_1._state else local_t2p_l1860_88df748d5e_1.get()
        local_t2p_l1861_7f3083a11d_2 = local_t2p_l1861_7f3083a11d_2._value if not local_t2p_l1861_7f3083a11d_2._state else local_t2p_l1861_7f3083a11d_2.get()
        local_t2p_l1862_6ea945241b_3 = local_t2p_l1862_6ea945241b_3._value if not local_t2p_l1862_6ea945241b_3._state else local_t2p_l1862_6ea945241b_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_38165026b8, unit_51fda80c043a, unit_8fb20d2375d2
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_38165026b8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_1 as unit_8fb20d2375d2
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_38165026b8 = True
    try:
        value_5 = local_t2p_l1859_4515f94886_0
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l1860_88df748d5e_1
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l1861_7f3083a11d_2
        value_10 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArgsFrom_102281____0784c8bac6(state, value_9, 0.0, True)
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l1862_6ea945241b_3
        value_13 = _Cell(value_12)
        value_14 = unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_7440fe89b4(state, value_6, value_8, value_11, value_13)
        return value_14
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7ffa503aa3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7ffa503aa3(state, local_t2p_l1965_cec1d26e1f_0, local_t2p_l1966_03eb18d02c_1, local_t2p_l1967_f4d726422e_2, local_t2p_l1968_aa7fe8e065_3, local_t2p_l1969_f58017f353_4, local_t2p_l1970_b71adb3bff_5, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7ffa503aa3"
    if not _by_value:
        local_t2p_l1965_cec1d26e1f_0 = local_t2p_l1965_cec1d26e1f_0._value if not local_t2p_l1965_cec1d26e1f_0._state else local_t2p_l1965_cec1d26e1f_0.get()
        local_t2p_l1969_f58017f353_4 = local_t2p_l1969_f58017f353_4._value if not local_t2p_l1969_f58017f353_4._state else local_t2p_l1969_f58017f353_4.get()
        local_t2p_l1970_b71adb3bff_5 = local_t2p_l1970_b71adb3bff_5._value if not local_t2p_l1970_b71adb3bff_5._state else local_t2p_l1970_b71adb3bff_5.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7ffa503aa3, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7ffa503aa3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7ffa503aa3 = True
    try:
        value_7 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l1971_717629dd55_7 = value_7
        value_9 = local_t2p_l1971_717629dd55_7
        value_10 = "defineProperty"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l1972_777f13de07_12 = value_12
        value_14 = local_t2p_l1971_717629dd55_7
        value_15 = local_t2p_l1972_777f13de07_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l1973_2f094d1985_16 = value_16
        value_18 = local_t2p_l1973_2f094d1985_16
        value_19 = local_t2p_l1971_717629dd55_7
        value_20 = local_t2p_l1972_777f13de07_12
        value_21 = local_t2p_l1969_f58017f353_4
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l1965_cec1d26e1f_0
        value_24 = _Cell(value_23)
        value_25 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l1974_d7cbbe605a_25 = value_25
        value_27 = local_t2p_l1974_d7cbbe605a_25
        value_28 = True
        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_28,))
        value_30 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_27, "configurable", value_29, True)
        value_31 = local_t2p_l1974_d7cbbe605a_25
        value_32 = True
        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_32,))
        value_34 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_31, "writable", value_33, True)
        value_35 = local_t2p_l1974_d7cbbe605a_25
        value_36 = local_t2p_l1970_b71adb3bff_5
        value_37 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_35, "value", value_36, True)
        value_38 = local_t2p_l1974_d7cbbe605a_25
        value_39 = value_38
        value_40 = _Cell(value_39)
        value_41 = _Vector([value_22, value_24, value_40], 3)
        local_t2p_l1975_bfdb10d27a_41 = _Cell(value_41)
        value_43 = local_t2p_l1975_bfdb10d27a_41
        value_44 = value_43
        value_45 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_44, True)
        value_46 = value_45
        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_47
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3f9d3d88c7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3f9d3d88c7(state, local_t2p_l2040_d7a048bb7f_0, local_t2p_l2041_07167ea18e_1, local_t2p_l2042_9a17d679af_2, local_t2p_l2043_6d6c4dfcc7_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3f9d3d88c7"
    if not _by_value:
        local_t2p_l2040_d7a048bb7f_0 = local_t2p_l2040_d7a048bb7f_0._value if not local_t2p_l2040_d7a048bb7f_0._state else local_t2p_l2040_d7a048bb7f_0.get()
        local_t2p_l2041_07167ea18e_1 = local_t2p_l2041_07167ea18e_1._value if not local_t2p_l2041_07167ea18e_1._state else local_t2p_l2041_07167ea18e_1.get()
        local_t2p_l2043_6d6c4dfcc7_3 = local_t2p_l2043_6d6c4dfcc7_3._value if not local_t2p_l2043_6d6c4dfcc7_3._state else local_t2p_l2043_6d6c4dfcc7_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3f9d3d88c7, unit_46f88973b4bb, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3f9d3d88c7:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_6 as unit_46f88973b4bb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3f9d3d88c7 = True
    try:
        value_5 = local_t2p_l2041_07167ea18e_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2043_6d6c4dfcc7_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2040_d7a048bb7f_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2043_6d6c4dfcc7_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_46f88973b4bb.fn____npm_cache_packages_e149b34141797f1bdf_ac9d819f34(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fd227e1e1d = False
def fn____npm_cache_packages_e149b34141797f1bdf_fd227e1e1d(state, local_t2p_l2132_a3de062bdb_0, local_t2p_l2133_a1f614e70a_1, local_t2p_l2134_d72e05915b_2, local_t2p_l2135_a8c0a85d66_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fd227e1e1d"
    if not _by_value:
        local_t2p_l2132_a3de062bdb_0 = local_t2p_l2132_a3de062bdb_0._value if not local_t2p_l2132_a3de062bdb_0._state else local_t2p_l2132_a3de062bdb_0.get()
        local_t2p_l2133_a1f614e70a_1 = local_t2p_l2133_a1f614e70a_1._value if not local_t2p_l2133_a1f614e70a_1._state else local_t2p_l2133_a1f614e70a_1.get()
        local_t2p_l2135_a8c0a85d66_3 = local_t2p_l2135_a8c0a85d66_3._value if not local_t2p_l2135_a8c0a85d66_3._state else local_t2p_l2135_a8c0a85d66_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fd227e1e1d, unit_377699ecef4b, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fd227e1e1d:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_2 as unit_377699ecef4b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fd227e1e1d = True
    try:
        value_5 = local_t2p_l2133_a1f614e70a_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2135_a8c0a85d66_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2132_a3de062bdb_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2135_a8c0a85d66_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_d9219009b8(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_40335383a5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_40335383a5(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_40335383a5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_40335383a5, unit_73e301235121, unit_b64f2ca93958
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_40335383a5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_a as unit_b64f2ca93958
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_40335383a5 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_fb623eef58(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_fb623eef58, invoke, clone, state._function_code(unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_fb623eef58), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:12171", "createTransparentProxy", 1.0, "function createTransparentProxy(getter) {\n    let target;\n    return new Proxy({}, {\n        get(_, prop, receiver) {\n            target ?? (target = getter());\n            return Reflect.get(target, prop, receiver);\n        },\n        set(_, prop, value, receiver) {\n            target ?? (target = getter());\n            return Reflect.set(target, prop, value, receiver);\n        },\n        has(_, prop) {\n            target ?? (target = getter());\n            return Reflect.has(target, prop);\n        },\n        deleteProperty(_, prop) {\n            target ?? (target = getter());\n            return Reflect.deleteProperty(target, prop);\n        },\n        ownKeys(_) {\n            target ?? (target = getter());\n            return Reflect.ownKeys(target);\n        },\n        getOwnPropertyDescriptor(_, prop) {\n            target ?? (target = getter());\n            return Reflect.getOwnPropertyDescriptor(target, prop);\n        },\n        defineProperty(_, prop, descriptor) {\n            target ?? (target = getter());\n            return Reflect.defineProperty(target, prop, descriptor);\n        },\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_37205f5fff = False
def fn____npm_cache_packages_e149b34141797f1bdf_37205f5fff(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_37205f5fff"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_37205f5fff, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_37205f5fff:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_37205f5fff = True
    _leaf_result = None
    value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c386d22ab9
    value_1 = value_1._value if not value_1._state else value_1.get()
    _leaf_result = value_1
    return _leaf_result

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0659520625 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0659520625(state, local_t2p_l2220_a1cb645d3d_0, local_t2p_l2221_8df52da5c4_1, local_t2p_l2222_483c1c1ad0_2, local_t2p_l2223_9cfcc964e7_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0659520625"
    if not _by_value:
        local_t2p_l2220_a1cb645d3d_0 = local_t2p_l2220_a1cb645d3d_0._value if not local_t2p_l2220_a1cb645d3d_0._state else local_t2p_l2220_a1cb645d3d_0.get()
        local_t2p_l2221_8df52da5c4_1 = local_t2p_l2221_8df52da5c4_1._value if not local_t2p_l2221_8df52da5c4_1._state else local_t2p_l2221_8df52da5c4_1.get()
        local_t2p_l2223_9cfcc964e7_3 = local_t2p_l2223_9cfcc964e7_3._value if not local_t2p_l2223_9cfcc964e7_3._state else local_t2p_l2223_9cfcc964e7_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0659520625, unit_178ba6e42234, unit_51fda80c043a
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0659520625:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_9 as unit_178ba6e42234
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0659520625 = True
    try:
        value_5 = local_t2p_l2221_8df52da5c4_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2223_9cfcc964e7_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2220_a1cb645d3d_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2223_9cfcc964e7_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_71d1a53315(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fd4ead0ce4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_fd4ead0ce4(state, local_t2p_l2236_4678a28fb0_0, local_t2p_l2237_6750f387a5_1, local_t2p_l2238_9b79c57cb6_2, local_t2p_l2239_37526dad64_3, _by_value=False):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fd4ead0ce4"
    if not _by_value:
        local_t2p_l2236_4678a28fb0_0 = local_t2p_l2236_4678a28fb0_0._value if not local_t2p_l2236_4678a28fb0_0._state else local_t2p_l2236_4678a28fb0_0.get()
        local_t2p_l2237_6750f387a5_1 = local_t2p_l2237_6750f387a5_1._value if not local_t2p_l2237_6750f387a5_1._state else local_t2p_l2237_6750f387a5_1.get()
        local_t2p_l2239_37526dad64_3 = local_t2p_l2239_37526dad64_3._value if not local_t2p_l2239_37526dad64_3._state else local_t2p_l2239_37526dad64_3.get()
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fd4ead0ce4, unit_51fda80c043a, unit_62b9d80a1bba
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fd4ead0ce4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_4 as unit_62b9d80a1bba
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fd4ead0ce4 = True
    try:
        value_5 = local_t2p_l2237_6750f387a5_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l2239_37526dad64_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l2236_4678a28fb0_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l2239_37526dad64_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = local_t2p_l2239_37526dad64_3
        value_14 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_13, 1.0, True)
        value_15 = unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_c3c03d4db2(state, value_6, value_8, value_10, value_12, value_14, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_69fd9415a3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_69fd9415a3(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_69fd9415a3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_69fd9415a3, unit_377699ecef4b, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_69fd9415a3:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_2 as unit_377699ecef4b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_69fd9415a3 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_d001c606ba(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_d001c606ba, invoke, clone, state._function_code(unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_d001c606ba), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:28781", "derived", 2.0, "function derived(computes, table) {\n    for (const key in computes) {\n        const compute = computes[key];\n        // an object literal's accessor is configurable and enumerable, and `members` copies the descriptor as written\n        Object.defineProperty(table, key, {\n            configurable: true,\n            enumerable: true,\n            get() {\n                return own(this, key, compute(this));\n            },\n            set(value) {\n                own(this, key, value);\n            },\n        });\n    }\n    return table;\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_49f1054a08 = False
def fn____npm_cache_packages_e149b34141797f1bdf_49f1054a08(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_49f1054a08"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_49f1054a08, unit_46f88973b4bb, unit_73e301235121
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_49f1054a08:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_6 as unit_46f88973b4bb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_49f1054a08 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_46f88973b4bb.fn____npm_cache_packages_e149b34141797f1bdf_db09bfdecd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_46f88973b4bb.fn____npm_cache_packages_e149b34141797f1bdf_db09bfdecd, invoke, clone, state._function_code(unit_46f88973b4bb.fn____npm_cache_packages_e149b34141797f1bdf_db09bfdecd), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:32925", "installLazyProp", 4.0, "function installLazyProp(inst, key, make, enumerable) {\n    const proto = claim(inst, key);\n    if (!proto)\n        return;\n    Object.defineProperty(proto, key, {\n        configurable: true,\n        get() {\n            // Shadowed before computing, so a re-entrant read from a self-referential shape resolves to undefined instead of running the getter again. A data property rather than an accessor: an own accessor is the dictionary-mode transition this exists to avoid.\n            const desc = { configurable: true, writable: true, enumerable, value: undefined };\n            Object.defineProperty(this, key, desc);\n            // a compute that throws leaves the shadow behind, so later reads answer undefined instead of re-throwing; `defineLazy` did the same, and `defineLazyInternal`'s delete-on-catch would cost bytes in every bundle for a case only a throwing user getter reaches\n            desc.value = make(this);\n            Object.defineProperty(this, key, desc);\n            return desc.value;\n        },\n        set(value) {\n            Object.defineProperty(this, key, { configurable: true, writable: true, enumerable, value });\n        },\n    });\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_854dfcf254 = False
def fn____npm_cache_packages_e149b34141797f1bdf_854dfcf254(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_854dfcf254"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_854dfcf254, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_854dfcf254:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_854dfcf254 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "breaker", False, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
