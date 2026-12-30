# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_entry_ts_t2p_me_746d9d5d75 = False
def fn_vendor_loader_src_config_entry_ts_t2p_me_746d9d5d75(state, local_t2p_l94_457d2acd90_0, local_t2p_l95_83189293b8_1, local_t2p_l96_15cb31a92e_2, local_t2p_l97_710aa6b62f_3, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_me_746d9d5d75"
    if not _by_value:
        local_t2p_l96_15cb31a92e_2 = local_t2p_l96_15cb31a92e_2._value if not local_t2p_l96_15cb31a92e_2._state else local_t2p_l96_15cb31a92e_2.get()
        local_t2p_l97_710aa6b62f_3 = local_t2p_l97_710aa6b62f_3._value if not local_t2p_l97_710aa6b62f_3._state else local_t2p_l97_710aa6b62f_3.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_me_746d9d5d75, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_5eff9a3dc39c, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_me_746d9d5d75:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.cosmokit.src import index_58ce598c87 as unit_5eff9a3dc39c
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_me_746d9d5d75 = True
    try:
        value_5 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "Object", True, True)
        local_t2p_l98_fb80d8a83a_5 = value_5
        value_7 = local_t2p_l98_fb80d8a83a_5
        value_8 = "entries"
        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
        value_10 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_7, value_9, True)
        local_t2p_l99_92f082e013_10 = value_10
        value_12 = local_t2p_l98_fb80d8a83a_5
        value_13 = local_t2p_l99_92f082e013_10
        value_14 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_12, value_13, True)
        local_t2p_l100_b145b592de_14 = value_14
        value_16 = local_t2p_l100_b145b592de_14
        value_17 = local_t2p_l98_fb80d8a83a_5
        value_18 = local_t2p_l99_92f082e013_10
        value_19 = local_t2p_l97_710aa6b62f_3
        value_20 = _Cell(value_19)
        value_21 = _Vector([value_20], 1)
        local_t2p_l101_11840e347f_21 = _Cell(value_21)
        value_23 = local_t2p_l101_11840e347f_21
        value_24 = value_23
        value_25 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_16, value_17, value_18, value_24, True)
        value_26 = value_25
        value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsForOfStart_284206____aeeee07127(state, value_26, True)
        local_t2p_l102_cfdbf1cea5_27 = value_27
        value_29 = local_t2p_l102_cfdbf1cea5_27
        value_30 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_29, 0.0, True)
        local_t2p_l103_c6600a5705_30 = value_30
        value_32 = None
        try:
            try:
                while True:
                    value_34 = local_t2p_l103_c6600a5705_30
                    value_35 = value_34 >= 0.0
                    value_36 = value_35
                    if not value_36:
                        break
                    try:
                        def value_37():
                            nonlocal local_t2p_l103_c6600a5705_30, local_t2p_l96_15cb31a92e_2, local_t2p_l97_710aa6b62f_3
                            value_38 = local_t2p_l102_cfdbf1cea5_27
                            value_39 = local_t2p_l103_c6600a5705_30
                            value_40 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsForOfAt_289047____56f5fc81da(state, value_38, value_39, True)
                            value_41 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472(state, value_40, True)
                            local_t2p_l104_7e36effbcb_41 = value_41
                            local_t2p_l105_94afa48e74_42 = _Cell(None, False)
                            value_44 = None
                            try:
                                try:
                                    value_46 = local_t2p_l104_7e36effbcb_41
                                    value_47 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_46, 0.0, True)
                                    value_48 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToStringChecked_134157__1e1f6b0e9d(state, value_47, True)
                                    local_t2p_l105_94afa48e74_42._value = value_48
                                    local_t2p_l105_94afa48e74_42._state = 0
                                except _Thrown as value_45:
                                    if value_45.type_key == "_exception_e18b50ad06c684":
                                        local_t2p_l106_ce297db04e_48 = _Cell(value_45.value)
                                        value_50 = None
                                        try:
                                            try:
                                                def value_52():
                                                    nonlocal local_t2p_l103_c6600a5705_30, local_t2p_l96_15cb31a92e_2, local_t2p_l97_710aa6b62f_3
                                                    value_53 = None
                                                    try:
                                                        try:
                                                            value_55 = local_t2p_l104_7e36effbcb_41
                                                            value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_55, True)
                                                        except _Thrown as value_54:
                                                            if value_54.type_key == "_exception_e18b50ad06c684":
                                                                local_t2p_l107_4e12ac27c8_56 = _Cell(value_54.value)
                                                            else:
                                                                raise
                                                    except BaseException as value_54:
                                                        value_53 = value_54
                                                    if not isinstance(value_53, (_Exit, _Abort)):
                                                        try:
                                                            with _Unwinding(state, value_53):
                                                                pass
                                                        except BaseException as value_54:
                                                            value_53 = value_54
                                                    if value_53 is not None:
                                                        raise value_53
                                                value_52()
                                            except _Thrown as value_51:
                                                if value_51.type_key == "_exception_e18b50ad06c684":
                                                    local_t2p_l108_d9cd7b3475_57 = _Cell(value_51.value)
                                                else:
                                                    raise
                                        except BaseException as value_51:
                                            value_50 = value_51
                                        if not isinstance(value_50, (_Exit, _Abort)):
                                            try:
                                                with _Unwinding(state, value_50):
                                                    pass
                                            except BaseException as value_51:
                                                value_50 = value_51
                                        if value_50 is not None:
                                            raise value_50
                                        value_59 = local_t2p_l106_ce297db04e_48._value if not local_t2p_l106_ce297db04e_48._state else local_t2p_l106_ce297db04e_48.get()
                                        raise _Thrown("_exception_e18b50ad06c684", value_59, True)
                                    else:
                                        raise
                            except BaseException as value_45:
                                value_44 = value_45
                            if not isinstance(value_44, (_Exit, _Abort)):
                                try:
                                    with _Unwinding(state, value_44):
                                        pass
                                except BaseException as value_45:
                                    value_44 = value_45
                            if value_44 is not None:
                                raise value_44
                            value_60 = local_t2p_l105_94afa48e74_42._value if not local_t2p_l105_94afa48e74_42._state else local_t2p_l105_94afa48e74_42.get()
                            value_61 = value_60
                            local_t2p_l109_9cb708f1bd_61 = value_61
                            local_t2p_l110_ea352cdc7a_62 = _Cell(None, False)
                            value_64 = None
                            try:
                                try:
                                    value_66 = local_t2p_l104_7e36effbcb_41
                                    value_67 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_66, 1.0, True)
                                    local_t2p_l110_ea352cdc7a_62._value = value_67
                                    local_t2p_l110_ea352cdc7a_62._state = 0
                                except _Thrown as value_65:
                                    if value_65.type_key == "_exception_e18b50ad06c684":
                                        local_t2p_l111_90fcc95819_67 = _Cell(value_65.value)
                                        value_69 = None
                                        try:
                                            try:
                                                def value_71():
                                                    nonlocal local_t2p_l103_c6600a5705_30, local_t2p_l109_9cb708f1bd_61, local_t2p_l96_15cb31a92e_2, local_t2p_l97_710aa6b62f_3
                                                    value_72 = None
                                                    try:
                                                        try:
                                                            value_74 = local_t2p_l104_7e36effbcb_41
                                                            value_75 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_74, True)
                                                        except _Thrown as value_73:
                                                            if value_73.type_key == "_exception_e18b50ad06c684":
                                                                local_t2p_l112_d2555c70f0_75 = _Cell(value_73.value)
                                                            else:
                                                                raise
                                                    except BaseException as value_73:
                                                        value_72 = value_73
                                                    if not isinstance(value_72, (_Exit, _Abort)):
                                                        try:
                                                            with _Unwinding(state, value_72):
                                                                pass
                                                        except BaseException as value_73:
                                                            value_72 = value_73
                                                    if value_72 is not None:
                                                        raise value_72
                                                value_71()
                                            except _Thrown as value_70:
                                                if value_70.type_key == "_exception_e18b50ad06c684":
                                                    local_t2p_l113_2af19f2002_76 = _Cell(value_70.value)
                                                else:
                                                    raise
                                        except BaseException as value_70:
                                            value_69 = value_70
                                        if not isinstance(value_69, (_Exit, _Abort)):
                                            try:
                                                with _Unwinding(state, value_69):
                                                    pass
                                            except BaseException as value_70:
                                                value_69 = value_70
                                        if value_69 is not None:
                                            raise value_69
                                        value_78 = local_t2p_l111_90fcc95819_67._value if not local_t2p_l111_90fcc95819_67._state else local_t2p_l111_90fcc95819_67.get()
                                        raise _Thrown("_exception_e18b50ad06c684", value_78, True)
                                    else:
                                        raise
                            except BaseException as value_65:
                                value_64 = value_65
                            if not isinstance(value_64, (_Exit, _Abort)):
                                try:
                                    with _Unwinding(state, value_64):
                                        pass
                                except BaseException as value_65:
                                    value_64 = value_65
                            if value_64 is not None:
                                raise value_64
                            value_79 = local_t2p_l110_ea352cdc7a_62._value if not local_t2p_l110_ea352cdc7a_62._state else local_t2p_l110_ea352cdc7a_62.get()
                            value_80 = value_79
                            local_t2p_l114_c1b047f1d0_80 = value_80
                            value_82 = local_t2p_l104_7e36effbcb_41
                            value_83 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9(state, value_82, 2.0, True)
                            value_84 = state.global_vendor_cosmokit_src_index_ts_t2p_module__15ef790459
                            value_84 = value_84._value if not value_84._state else value_84.get()
                            value_85 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_84, "isNullable", "isNullable", True)
                            value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            value_87 = local_t2p_l114_c1b047f1d0_80
                            value_88 = _Cell(value_87)
                            value_89 = _Vector([value_88], 1)
                            local_t2p_l115_7d3eede67d_89 = _Cell(value_89)
                            value_91 = local_t2p_l115_7d3eede67d_89
                            value_92 = value_91
                            value_93 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_85, value_86, value_92, "isNullable", True, True)
                            value_94 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_93, True)
                            if value_94:
                                value_95 = local_t2p_l96_15cb31a92e_2
                                value_96 = local_t2p_l109_9cb708f1bd_61
                                value_97 = value_96
                                value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_97,))
                                value_99 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDeleteKeyMode_354965____481a7d089b(state, value_95, value_98, True, True)
                                value_100 = value_99
                                value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_100,))
                            else:
                                value_102 = local_t2p_l96_15cb31a92e_2
                                local_t2p_l116_1b5eaeac14_102 = value_102
                                value_104 = local_t2p_l109_9cb708f1bd_61
                                value_105 = value_104
                                value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_105,))
                                local_t2p_l117_eddef7ff3e_106 = value_106
                                value_108 = local_t2p_l114_c1b047f1d0_80
                                local_t2p_l118_0f6ac37989_108 = value_108
                                value_110 = local_t2p_l116_1b5eaeac14_102
                                value_111 = local_t2p_l117_eddef7ff3e_106
                                value_112 = local_t2p_l118_0f6ac37989_108
                                value_113 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSetKeyMode_354490____2404afdcf5(state, value_110, value_111, value_112, True, True)
                                value_114 = local_t2p_l118_0f6ac37989_108
                                value_115 = value_114
                                value_116 = value_115
                        value_37()
                    except _Continue:
                        pass
                    except _Break:
                        break
                    try:
                        def value_117():
                            nonlocal local_t2p_l103_c6600a5705_30, local_t2p_l96_15cb31a92e_2, local_t2p_l97_710aa6b62f_3
                            value_118 = local_t2p_l102_cfdbf1cea5_27
                            value_119 = local_t2p_l103_c6600a5705_30
                            value_120 = value_119 + 1.0
                            value_121 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfNext_287520____888bf17603(state, value_118, value_120, True)
                            local_t2p_l103_c6600a5705_30 = value_121
                        value_117()
                    except _Continue:
                        continue
                    except _Break:
                        break
            except _Thrown as value_33:
                if value_33.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l119_ee62bc8e3f_121 = _Cell(value_33.value)
                    value_123 = None
                    try:
                        try:
                            def value_125():
                                nonlocal local_t2p_l103_c6600a5705_30, local_t2p_l96_15cb31a92e_2, local_t2p_l97_710aa6b62f_3
                                value_126 = local_t2p_l102_cfdbf1cea5_27
                                value_127 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_126, True)
                            value_125()
                        except _Thrown as value_124:
                            if value_124.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l120_83e9545801_127 = _Cell(value_124.value)
                            else:
                                raise
                    except BaseException as value_124:
                        value_123 = value_124
                    if not isinstance(value_123, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_123):
                                pass
                        except BaseException as value_124:
                            value_123 = value_124
                    if value_123 is not None:
                        raise value_123
                    value_129 = local_t2p_l119_ee62bc8e3f_121._value if not local_t2p_l119_ee62bc8e3f_121._state else local_t2p_l119_ee62bc8e3f_121.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_129, True)
                else:
                    raise
        except BaseException as value_33:
            value_32 = value_33
        if not isinstance(value_32, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_32):
                    value_130 = local_t2p_l102_cfdbf1cea5_27
                    value_131 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForOfClose_286668____964b5bc6b7(state, value_130, True)
            except BaseException as value_33:
                value_32 = value_33
        if value_32 is not None:
            raise value_32
        value_132 = local_t2p_l96_15cb31a92e_2
        raise _Return(value_132)
        value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_133)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_5004de69a5 = False
def fn_vendor_loader_src_config_entry_ts_t2p_ca_5004de69a5(state, local_t2p_l121_e79894b9e9_0, local_t2p_l122_6062ad4e09_1, local_t2p_l123_b768544202_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_ca_5004de69a5"
    if not _by_value:
        local_t2p_l121_e79894b9e9_0 = local_t2p_l121_e79894b9e9_0._value if not local_t2p_l121_e79894b9e9_0._state else local_t2p_l121_e79894b9e9_0.get()
        local_t2p_l122_6062ad4e09_1 = local_t2p_l122_6062ad4e09_1._value if not local_t2p_l122_6062ad4e09_1._state else local_t2p_l122_6062ad4e09_1.get()
        local_t2p_l123_b768544202_2 = local_t2p_l123_b768544202_2._value if not local_t2p_l123_b768544202_2._state else local_t2p_l123_b768544202_2.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_5004de69a5, unit_51fda80c043a
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_5004de69a5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_5004de69a5 = True
    try:
        value_4 = local_t2p_l121_e79894b9e9_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l122_6062ad4e09_1
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l123_b768544202_2
        value_9 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_8, 0.0, True)
        value_10 = local_t2p_l123_b768544202_2
        value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, 1.0, True)
        value_12 = fn_vendor_loader_src_config_entry_ts_t2p_me_746d9d5d75(state, value_5, value_7, value_9, value_11, True)
        return value_12
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_e45008487b = False
def fn_vendor_loader_src_config_entry_ts_t2p_ca_e45008487b(state, local_t2p_l145_0cd52f4c23_0, local_t2p_l146_e0c98ecf34_1, local_t2p_l147_f90dc91665_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_ca_e45008487b"
    if not _by_value:
        local_t2p_l145_0cd52f4c23_0 = local_t2p_l145_0cd52f4c23_0._value if not local_t2p_l145_0cd52f4c23_0._state else local_t2p_l145_0cd52f4c23_0.get()
        local_t2p_l146_e0c98ecf34_1 = local_t2p_l146_e0c98ecf34_1._value if not local_t2p_l146_e0c98ecf34_1._state else local_t2p_l146_e0c98ecf34_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_e45008487b, unit_f2de9e85d636
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_e45008487b:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_c as unit_f2de9e85d636
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_e45008487b = True
    try:
        value_4 = local_t2p_l145_0cd52f4c23_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l146_e0c98ecf34_1
        value_7 = unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_me_e1424a08f9(state, value_5, value_6, True)
        return value_7
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_6d38336a18 = False
def fn_vendor_loader_src_config_entry_ts_t2p_ca_6d38336a18(state, local_t2p_l165_e9f40e69ab_0, local_t2p_l166_17780fbaaa_1, local_t2p_l167_539316a31d_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_ca_6d38336a18"
    if not _by_value:
        local_t2p_l165_e9f40e69ab_0 = local_t2p_l165_e9f40e69ab_0._value if not local_t2p_l165_e9f40e69ab_0._state else local_t2p_l165_e9f40e69ab_0.get()
        local_t2p_l166_17780fbaaa_1 = local_t2p_l166_17780fbaaa_1._value if not local_t2p_l166_17780fbaaa_1._state else local_t2p_l166_17780fbaaa_1.get()
        local_t2p_l167_539316a31d_2 = local_t2p_l167_539316a31d_2._value if not local_t2p_l167_539316a31d_2._state else local_t2p_l167_539316a31d_2.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_6d38336a18, unit_51fda80c043a, unit_cccee44d9889
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_6d38336a18:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_5 as unit_cccee44d9889
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_6d38336a18 = True
    try:
        value_4 = local_t2p_l165_e9f40e69ab_0
        value_5 = _Cell(value_4)
        value_6 = local_t2p_l166_17780fbaaa_1
        value_7 = local_t2p_l167_539316a31d_2
        value_8 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_7, 0.0, True)
        value_9 = unit_cccee44d9889.fn_vendor_loader_src_config_entry_ts_t2p_me_4851fbd95a(state, value_5, value_6, value_8, True)
        return value_9
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_5f436cc823 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_5f436cc823(state, local_t2p_l208_22c452a454_0, local_t2p_l209_724b6680cc_1, local_t2p_l210_0f00f135c2_2, local_t2p_l211_804722c2e7_3, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_5f436cc823"
    if not _by_value:
        local_t2p_l208_22c452a454_0 = local_t2p_l208_22c452a454_0._value if not local_t2p_l208_22c452a454_0._state else local_t2p_l208_22c452a454_0.get()
        local_t2p_l209_724b6680cc_1 = local_t2p_l209_724b6680cc_1._value if not local_t2p_l209_724b6680cc_1._state else local_t2p_l209_724b6680cc_1.get()
        local_t2p_l210_0f00f135c2_2 = local_t2p_l210_0f00f135c2_2._value if not local_t2p_l210_0f00f135c2_2._state else local_t2p_l210_0f00f135c2_2.get()
        local_t2p_l211_804722c2e7_3 = local_t2p_l211_804722c2e7_3._value if not local_t2p_l211_804722c2e7_3._state else local_t2p_l211_804722c2e7_3.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_5f436cc823, unit_5050791fda55, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_5f436cc823:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_4 as unit_5050791fda55
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_5f436cc823 = True
    try:
        value_5 = local_t2p_l211_804722c2e7_3
        value_6 = local_t2p_l211_804722c2e7_3
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6, True)
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncBeginForOf_17608__7ca99ba829(state, value_5, value_7, "", True)
        value_9 = local_t2p_l211_804722c2e7_3
        value_10 = local_t2p_l208_22c452a454_0
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l209_724b6680cc_1
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l210_0f00f135c2_2
        value_15 = _Cell(value_14)
        def value_16(capture0, capture1, capture2):
            def invoke(argument3):
                return unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_as_9e5802ebb1(state, capture0, capture1, capture2, _Cell(argument3))
            def clone():
                value_17 = capture0._value if not capture0._state else capture0.get()
                value_18 = _storage._copy_e18b50ad06c684(value_17, True)
                value_19 = _Cell(value_18)
                value_20 = capture1._value if not capture1._state else capture1.get()
                value_21 = _Cell(value_20)
                value_22 = capture2._value if not capture2._state else capture2.get()
                value_23 = _Cell(value_22)
                return value_16(value_19, value_21, value_23)
            return _Function(unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_as_9e5802ebb1, invoke, clone, state._function_code(unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_as_9e5802ebb1), (state, capture0, capture1, capture2,))
        value_24 = value_16(value_11, value_13, value_15)
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_24, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_ae4a41598e = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_ae4a41598e(state, local_t2p_l281_864fd093f5_0, local_t2p_l282_eccd916f33_1, local_t2p_l283_a60f7df81f_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_ae4a41598e"
    if not _by_value:
        local_t2p_l281_864fd093f5_0 = local_t2p_l281_864fd093f5_0._value if not local_t2p_l281_864fd093f5_0._state else local_t2p_l281_864fd093f5_0.get()
        local_t2p_l282_eccd916f33_1 = local_t2p_l282_eccd916f33_1._value if not local_t2p_l282_eccd916f33_1._state else local_t2p_l282_eccd916f33_1.get()
        local_t2p_l283_a60f7df81f_2 = local_t2p_l283_a60f7df81f_2._value if not local_t2p_l283_a60f7df81f_2._state else local_t2p_l283_a60f7df81f_2.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_ae4a41598e, unit_51fda80c043a, unit_a28d0c353178, unit_ecae808e6081
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_ae4a41598e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_8 as unit_ecae808e6081
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_ae4a41598e = True
    try:
        value_4 = local_t2p_l282_eccd916f33_1
        value_5 = local_t2p_l283_a60f7df81f_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_4, value_5, True)
        local_t2p_l284_dfa7d30a39_6 = value_6
        value_8 = None
        try:
            try:
                value_10 = local_t2p_l284_dfa7d30a39_6
                value_11 = local_t2p_l283_a60f7df81f_2
                value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_10, "@t2:async:3827:3841:parameterInput", value_12, True)
                value_14 = local_t2p_l284_dfa7d30a39_6
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_14, "diff_3827", "diff", True, True)
                value_16 = local_t2p_l284_dfa7d30a39_6
                value_17 = local_t2p_l281_864fd093f5_0
                value_18 = _Cell(value_17)
                def value_19(capture0):
                    def invoke(argument1):
                        return unit_ecae808e6081.fn_vendor_loader_src_config_entry_ts_t2p_as_f8eb247e18(state, capture0, _Cell(argument1))
                    def clone():
                        value_20 = capture0._value if not capture0._state else capture0.get()
                        value_21 = _Cell(value_20)
                        return value_19(value_21)
                    return _Function(unit_ecae808e6081.fn_vendor_loader_src_config_entry_ts_t2p_as_f8eb247e18, invoke, clone, state._function_code(unit_ecae808e6081.fn_vendor_loader_src_config_entry_ts_t2p_as_f8eb247e18), (state, capture0,))
                value_22 = value_19(value_18)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_16, value_22, True)
                raise _Return(value_23)
            except _Thrown as value_9:
                if value_9.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l285_2425caa580_23 = _Cell(value_9.value)
                    value_25 = local_t2p_l284_dfa7d30a39_6
                    value_26 = local_t2p_l285_2425caa580_23._value if not local_t2p_l285_2425caa580_23._state else local_t2p_l285_2425caa580_23.get()
                    value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_25, value_26, True)
                    value_28 = local_t2p_l284_dfa7d30a39_6
                    value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_28, True)
                    raise _Return(value_29)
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_eb1cc06255 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_eb1cc06255(state, local_t2p_l288_8122bdc4d3_0, local_t2p_l289_4cb4af9464_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_eb1cc06255"
    if not _by_value:
        local_t2p_l288_8122bdc4d3_0 = local_t2p_l288_8122bdc4d3_0._value if not local_t2p_l288_8122bdc4d3_0._state else local_t2p_l288_8122bdc4d3_0.get()
        local_t2p_l289_4cb4af9464_1 = local_t2p_l289_4cb4af9464_1._value if not local_t2p_l289_4cb4af9464_1._state else local_t2p_l289_4cb4af9464_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_eb1cc06255, unit_73fb79184e9a, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_eb1cc06255:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_9 as unit_73fb79184e9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_eb1cc06255 = True
    try:
        value_3 = local_t2p_l289_4cb4af9464_1
        value_4 = local_t2p_l289_4cb4af9464_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = local_t2p_l288_8122bdc4d3_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_as_60e70dc189(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_as_60e70dc189, invoke, clone, state._function_code(unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_as_60e70dc189), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_3, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_3b642ff216 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_3b642ff216(state, local_t2p_l317_421895d534_0, local_t2p_l318_9016ab678c_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_3b642ff216"
    if not _by_value:
        local_t2p_l317_421895d534_0 = local_t2p_l317_421895d534_0._value if not local_t2p_l317_421895d534_0._state else local_t2p_l317_421895d534_0.get()
        local_t2p_l318_9016ab678c_1 = local_t2p_l318_9016ab678c_1._value if not local_t2p_l318_9016ab678c_1._state else local_t2p_l318_9016ab678c_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_3b642ff216, unit_a28d0c353178, unit_cccee44d9889
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_3b642ff216:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_5 as unit_cccee44d9889
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_3b642ff216 = True
    try:
        value_3 = local_t2p_l318_9016ab678c_1
        value_4 = local_t2p_l318_9016ab678c_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = local_t2p_l317_421895d534_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_cccee44d9889.fn_vendor_loader_src_config_entry_ts_t2p_as_732e482e8c(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_cccee44d9889.fn_vendor_loader_src_config_entry_ts_t2p_as_732e482e8c, invoke, clone, state._function_code(unit_cccee44d9889.fn_vendor_loader_src_config_entry_ts_t2p_as_732e482e8c), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_3, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_b825f0b1f1 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_b825f0b1f1(state, local_t2p_l396_9ca710b6bd_0, local_t2p_l397_42544d1d8d_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_b825f0b1f1"
    if not _by_value:
        local_t2p_l396_9ca710b6bd_0 = local_t2p_l396_9ca710b6bd_0._value if not local_t2p_l396_9ca710b6bd_0._state else local_t2p_l396_9ca710b6bd_0.get()
        local_t2p_l397_42544d1d8d_1 = local_t2p_l397_42544d1d8d_1._value if not local_t2p_l397_42544d1d8d_1._state else local_t2p_l397_42544d1d8d_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_b825f0b1f1, unit_8f2114b967b5, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_b825f0b1f1:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_3 as unit_8f2114b967b5
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_b825f0b1f1 = True
    try:
        value_3 = local_t2p_l397_42544d1d8d_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_3, "changes_5057", "changes", False, True)
        value_5 = local_t2p_l397_42544d1d8d_1
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_5, "volatileOnly_5316", "volatileOnly", False, True)
        value_7 = local_t2p_l397_42544d1d8d_1
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_7, "pending_5658", "pending", False, True)
        value_9 = local_t2p_l397_42544d1d8d_1
        value_10 = local_t2p_l396_9ca710b6bd_0
        value_11 = _Cell(value_10)
        def value_12(capture0):
            def invoke(argument1):
                return unit_8f2114b967b5.fn_vendor_loader_src_config_entry_ts_t2p_as_a5720c5eee(state, capture0, _Cell(argument1))
            def clone():
                value_13 = capture0._value if not capture0._state else capture0.get()
                value_14 = _Cell(value_13)
                return value_12(value_14)
            return _Function(unit_8f2114b967b5.fn_vendor_loader_src_config_entry_ts_t2p_as_a5720c5eee, invoke, clone, state._function_code(unit_8f2114b967b5.fn_vendor_loader_src_config_entry_ts_t2p_as_a5720c5eee), (state, capture0,))
        value_15 = value_12(value_11)
        value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_15, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_5e8a075928 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_5e8a075928(state, local_t2p_l406_d8306e591d_0, local_t2p_l407_abe4c55afc_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_5e8a075928"
    if not _by_value:
        local_t2p_l406_d8306e591d_0 = local_t2p_l406_d8306e591d_0._value if not local_t2p_l406_d8306e591d_0._state else local_t2p_l406_d8306e591d_0.get()
        local_t2p_l407_abe4c55afc_1 = local_t2p_l407_abe4c55afc_1._value if not local_t2p_l407_abe4c55afc_1._state else local_t2p_l407_abe4c55afc_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_5e8a075928, unit_4510969f2f81, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_5e8a075928:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_6 as unit_4510969f2f81
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_5e8a075928 = True
    try:
        value_3 = local_t2p_l407_abe4c55afc_1
        value_4 = local_t2p_l406_d8306e591d_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return unit_4510969f2f81.fn_vendor_loader_src_config_entry_ts_t2p_as_5fe283d185(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(unit_4510969f2f81.fn_vendor_loader_src_config_entry_ts_t2p_as_5fe283d185, invoke, clone, state._function_code(unit_4510969f2f81.fn_vendor_loader_src_config_entry_ts_t2p_as_5fe283d185), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_3, value_9, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_6356d77f1f = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_6356d77f1f(state, local_t2p_l410_988862de5b_0, local_t2p_l411_d1da75cbbd_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_6356d77f1f"
    if not _by_value:
        local_t2p_l410_988862de5b_0 = local_t2p_l410_988862de5b_0._value if not local_t2p_l410_988862de5b_0._state else local_t2p_l410_988862de5b_0.get()
        local_t2p_l411_d1da75cbbd_1 = local_t2p_l411_d1da75cbbd_1._value if not local_t2p_l411_d1da75cbbd_1._state else local_t2p_l411_d1da75cbbd_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_6356d77f1f, unit_a28d0c353178, unit_a3f5c78ce292, unit_cccee44d9889, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_6356d77f1f:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_5 as unit_cccee44d9889
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_6356d77f1f = True
    try:
        value_3 = local_t2p_l411_d1da75cbbd_1
        value_4 = local_t2p_l411_d1da75cbbd_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4, True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "fiber", True)
        local_t2p_l412_d6f2a82f83_6 = value_6
        value_8 = local_t2p_l412_d6f2a82f83_6
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_8, True)
        if value_9:
            value_11 = local_t2p_l411_d1da75cbbd_1
            value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_11, True)
            value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_12, "fiber", True)
            value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_13, "isDisposed", True)
            value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_14, True)
            value_16 = not (value_15)
            value_17 = value_16
            value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_17,))
            value_10 = value_18
        else:
            value_19 = local_t2p_l412_d6f2a82f83_6
            value_10 = value_19
        value_20 = value_10
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_20, True)
        value_22 = local_t2p_l411_d1da75cbbd_1
        value_23 = local_t2p_l410_988862de5b_0
        value_24 = _Cell(value_23)
        def value_25(capture0):
            def invoke(argument1):
                return unit_cccee44d9889.fn_vendor_loader_src_config_entry_ts_t2p_as_b752788127(state, capture0, _Cell(argument1))
            def clone():
                value_26 = capture0._value if not capture0._state else capture0.get()
                value_27 = _Cell(value_26)
                return value_25(value_27)
            return _Function(unit_cccee44d9889.fn_vendor_loader_src_config_entry_ts_t2p_as_b752788127, invoke, clone, state._function_code(unit_cccee44d9889.fn_vendor_loader_src_config_entry_ts_t2p_as_b752788127), (state, capture0,))
        value_28 = value_25(value_24)
        value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_22, value_28, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_4bc325095f = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_4bc325095f(state, local_t2p_l415_301f0c8f2d_0, local_t2p_l416_80449e707c_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_4bc325095f"
    if not _by_value:
        local_t2p_l415_301f0c8f2d_0 = local_t2p_l415_301f0c8f2d_0._value if not local_t2p_l415_301f0c8f2d_0._state else local_t2p_l415_301f0c8f2d_0.get()
        local_t2p_l416_80449e707c_1 = local_t2p_l416_80449e707c_1._value if not local_t2p_l416_80449e707c_1._state else local_t2p_l416_80449e707c_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_4bc325095f, unit_02bafc4f24fa, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_4bc325095f:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_2 as unit_02bafc4f24fa
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_4bc325095f = True
    try:
        value_3 = local_t2p_l416_80449e707c_1
        value_4 = local_t2p_l416_80449e707c_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4, True)
        value_6 = local_t2p_l415_301f0c8f2d_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_a4204a48d7(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_a4204a48d7, invoke, clone, state._function_code(unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_a4204a48d7), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_3, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_b969caf13f = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_b969caf13f(state, local_t2p_l450_ac16e4845a_0, local_t2p_l451_be64301109_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_b969caf13f"
    if not _by_value:
        local_t2p_l450_ac16e4845a_0 = local_t2p_l450_ac16e4845a_0._value if not local_t2p_l450_ac16e4845a_0._state else local_t2p_l450_ac16e4845a_0.get()
        local_t2p_l451_be64301109_1 = local_t2p_l451_be64301109_1._value if not local_t2p_l451_be64301109_1._state else local_t2p_l451_be64301109_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_b969caf13f, unit_02bafc4f24fa, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_b969caf13f:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_2 as unit_02bafc4f24fa
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_b969caf13f = True
    try:
        value_3 = local_t2p_l451_be64301109_1
        value_4 = local_t2p_l450_ac16e4845a_0
        value_5 = _Cell(value_4)
        def value_6(capture0):
            def invoke(argument1):
                return unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_37bb5b2b72(state, capture0, _Cell(argument1))
            def clone():
                value_7 = capture0._value if not capture0._state else capture0.get()
                value_8 = _Cell(value_7)
                return value_6(value_8)
            return _Function(unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_37bb5b2b72, invoke, clone, state._function_code(unit_02bafc4f24fa.fn_vendor_loader_src_config_entry_ts_t2p_as_37bb5b2b72), (state, capture0,))
        value_9 = value_6(value_5)
        value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_3, value_9, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_a824e2a0df = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_a824e2a0df(state, local_t2p_l461_2459c399db_0, local_t2p_l462_8dbc4a143e_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_a824e2a0df"
    if not _by_value:
        local_t2p_l461_2459c399db_0 = local_t2p_l461_2459c399db_0._value if not local_t2p_l461_2459c399db_0._state else local_t2p_l461_2459c399db_0.get()
        local_t2p_l462_8dbc4a143e_1 = local_t2p_l462_8dbc4a143e_1._value if not local_t2p_l462_8dbc4a143e_1._state else local_t2p_l462_8dbc4a143e_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_a824e2a0df, unit_a28d0c353178, unit_cccee44d9889
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_a824e2a0df:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_5 as unit_cccee44d9889
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_a824e2a0df = True
    try:
        value_3 = local_t2p_l462_8dbc4a143e_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_3, "legacy_4640", "legacy", False, True)
        value_5 = local_t2p_l462_8dbc4a143e_1
        value_6 = local_t2p_l461_2459c399db_0
        value_7 = _Cell(value_6)
        def value_8(capture0):
            def invoke(argument1):
                return unit_cccee44d9889.fn_vendor_loader_src_config_entry_ts_t2p_as_ba295f632f(state, capture0, _Cell(argument1))
            def clone():
                value_9 = capture0._value if not capture0._state else capture0.get()
                value_10 = _Cell(value_9)
                return value_8(value_10)
            return _Function(unit_cccee44d9889.fn_vendor_loader_src_config_entry_ts_t2p_as_ba295f632f, invoke, clone, state._function_code(unit_cccee44d9889.fn_vendor_loader_src_config_entry_ts_t2p_as_ba295f632f), (state, capture0,))
        value_11 = value_8(value_7)
        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_5, value_11, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_69d328ffa9 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_69d328ffa9(state, local_t2p_l483_22f2ebc3d5_0, local_t2p_l484_6f79ce13b2_1, local_t2p_l485_5c45851d91_2, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_69d328ffa9"
    if not _by_value:
        local_t2p_l483_22f2ebc3d5_0 = local_t2p_l483_22f2ebc3d5_0._value if not local_t2p_l483_22f2ebc3d5_0._state else local_t2p_l483_22f2ebc3d5_0.get()
        local_t2p_l484_6f79ce13b2_1 = local_t2p_l484_6f79ce13b2_1._value if not local_t2p_l484_6f79ce13b2_1._state else local_t2p_l484_6f79ce13b2_1.get()
        local_t2p_l485_5c45851d91_2 = local_t2p_l485_5c45851d91_2._value if not local_t2p_l485_5c45851d91_2._state else local_t2p_l485_5c45851d91_2.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_69d328ffa9, unit_51fda80c043a, unit_73fb79184e9a, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_69d328ffa9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_9 as unit_73fb79184e9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_69d328ffa9 = True
    try:
        value_4 = local_t2p_l484_6f79ce13b2_1
        value_5 = local_t2p_l485_5c45851d91_2
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_4, value_5, True)
        local_t2p_l486_cac44bebe9_6 = value_6
        value_8 = None
        try:
            try:
                value_10 = local_t2p_l486_cac44bebe9_6
                value_11 = local_t2p_l485_5c45851d91_2
                value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_10, "@t2:async:4565:4595:parameterInput", value_12, True)
                value_14 = local_t2p_l486_cac44bebe9_6
                value_15 = local_t2p_l485_5c45851d91_2
                value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 1.0, True)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_14, "@t2:async:4597:4611:parameterInput", value_16, True)
                value_18 = local_t2p_l486_cac44bebe9_6
                value_19 = local_t2p_l485_5c45851d91_2
                value_20 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_19, 2.0, True)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_18, "@t2:async:4613:4626:parameterInput", value_20, True)
                value_22 = local_t2p_l486_cac44bebe9_6
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_22, "options_4565", "options", True, True)
                value_24 = local_t2p_l486_cac44bebe9_6
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_24, "create_4597", "create", True, True)
                value_26 = local_t2p_l486_cac44bebe9_6
                value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_26, "force_4613", "force", True, True)
                value_28 = local_t2p_l486_cac44bebe9_6
                value_29 = local_t2p_l483_22f2ebc3d5_0
                value_30 = _Cell(value_29)
                def value_31(capture0):
                    def invoke(argument1):
                        return unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_as_f64177027e(state, capture0, _Cell(argument1))
                    def clone():
                        value_32 = capture0._value if not capture0._state else capture0.get()
                        value_33 = _Cell(value_32)
                        return value_31(value_33)
                    return _Function(unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_as_f64177027e, invoke, clone, state._function_code(unit_73fb79184e9a.fn_vendor_loader_src_config_entry_ts_t2p_as_f64177027e), (state, capture0,))
                value_34 = value_31(value_30)
                value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_28, value_34, True)
                raise _Return(value_35)
            except _Thrown as value_9:
                if value_9.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l487_b0a398fc1c_35 = _Cell(value_9.value)
                    value_37 = local_t2p_l486_cac44bebe9_6
                    value_38 = local_t2p_l487_b0a398fc1c_35._value if not local_t2p_l487_b0a398fc1c_35._state else local_t2p_l487_b0a398fc1c_35.get()
                    value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_37, value_38, True)
                    value_40 = local_t2p_l486_cac44bebe9_6
                    value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_40, True)
                    raise _Return(value_41)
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_631cdfa0e5 = False
def fn_vendor_loader_src_config_entry_ts_t2p_ca_631cdfa0e5(state, local_t2p_l498_469f77a78e_0, local_t2p_l499_e1383f4d52_1, local_t2p_l500_93817ce5d7_2, local_t2p_l501_1fb8749e80_3, local_t2p_l502_99e128b1e4_4, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_ca_631cdfa0e5"
    if not _by_value:
        local_t2p_l498_469f77a78e_0 = local_t2p_l498_469f77a78e_0._value if not local_t2p_l498_469f77a78e_0._state else local_t2p_l498_469f77a78e_0.get()
        local_t2p_l499_e1383f4d52_1 = local_t2p_l499_e1383f4d52_1._value if not local_t2p_l499_e1383f4d52_1._state else local_t2p_l499_e1383f4d52_1.get()
        local_t2p_l500_93817ce5d7_2 = local_t2p_l500_93817ce5d7_2._value if not local_t2p_l500_93817ce5d7_2._state else local_t2p_l500_93817ce5d7_2.get()
        local_t2p_l502_99e128b1e4_4 = local_t2p_l502_99e128b1e4_4._value if not local_t2p_l502_99e128b1e4_4._state else local_t2p_l502_99e128b1e4_4.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_631cdfa0e5, unit_51fda80c043a, unit_f2de9e85d636
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_631cdfa0e5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_c as unit_f2de9e85d636
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_631cdfa0e5 = True
    try:
        value_6 = local_t2p_l498_469f77a78e_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l502_99e128b1e4_4
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l499_e1383f4d52_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l500_93817ce5d7_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l502_99e128b1e4_4
        value_15 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_14, 0.0, True)
        value_16 = local_t2p_l502_99e128b1e4_4
        value_17 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_16, 1.0, True)
        value_18 = unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_fn_580d8bd8c5(state, value_7, value_9, value_11, value_13, value_15, value_17, True)
        return value_18
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_967fee8797 = False
def fn_vendor_loader_src_config_entry_ts_t2p_ca_967fee8797(state, local_t2p_l620_e3a4465859_0, local_t2p_l621_978a7447ec_1, local_t2p_l622_45ac3b43a3_2, local_t2p_l623_9ee99d117b_3, local_t2p_l624_a8286437f2_4, local_t2p_l625_0c37b66775_5, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_ca_967fee8797"
    if not _by_value:
        local_t2p_l620_e3a4465859_0 = local_t2p_l620_e3a4465859_0._value if not local_t2p_l620_e3a4465859_0._state else local_t2p_l620_e3a4465859_0.get()
        local_t2p_l621_978a7447ec_1 = local_t2p_l621_978a7447ec_1._value if not local_t2p_l621_978a7447ec_1._state else local_t2p_l621_978a7447ec_1.get()
        local_t2p_l622_45ac3b43a3_2 = local_t2p_l622_45ac3b43a3_2._value if not local_t2p_l622_45ac3b43a3_2._state else local_t2p_l622_45ac3b43a3_2.get()
        local_t2p_l623_9ee99d117b_3 = local_t2p_l623_9ee99d117b_3._value if not local_t2p_l623_9ee99d117b_3._state else local_t2p_l623_9ee99d117b_3.get()
        local_t2p_l625_0c37b66775_5 = local_t2p_l625_0c37b66775_5._value if not local_t2p_l625_0c37b66775_5._state else local_t2p_l625_0c37b66775_5.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_967fee8797, unit_2ba5cc3acfc5
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_967fee8797:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_1 as unit_2ba5cc3acfc5
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_ca_967fee8797 = True
    try:
        value_7 = local_t2p_l620_e3a4465859_0
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l621_978a7447ec_1
        value_10 = local_t2p_l625_0c37b66775_5
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l622_45ac3b43a3_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l623_9ee99d117b_3
        value_15 = _Cell(value_14)
        value_16 = unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_fn_fd22e102e8(state, value_8, value_9, value_11, value_13, value_15, True)
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_b15b04b2a1 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_b15b04b2a1(state, local_t2p_l843_fa5e63dcb0_0, local_t2p_l844_629c53ca5e_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_b15b04b2a1"
    if not _by_value:
        local_t2p_l844_629c53ca5e_1 = local_t2p_l844_629c53ca5e_1._value if not local_t2p_l844_629c53ca5e_1._state else local_t2p_l844_629c53ca5e_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_b15b04b2a1, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_b15b04b2a1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_b15b04b2a1 = True
    try:
        value_3 = local_t2p_l844_629c53ca5e_1
        value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_3, value_4, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_9440b02dca = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_9440b02dca(state, local_t2p_l862_a313879781_0, local_t2p_l863_185c50f04b_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_9440b02dca"
    if not _by_value:
        local_t2p_l862_a313879781_0 = local_t2p_l862_a313879781_0._value if not local_t2p_l862_a313879781_0._state else local_t2p_l862_a313879781_0.get()
        local_t2p_l863_185c50f04b_1 = local_t2p_l863_185c50f04b_1._value if not local_t2p_l863_185c50f04b_1._state else local_t2p_l863_185c50f04b_1.get()
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_9440b02dca, unit_40369aa6799f, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_9440b02dca:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_f as unit_40369aa6799f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_9440b02dca = True
    try:
        value_3 = local_t2p_l863_185c50f04b_1
        value_4 = local_t2p_l863_185c50f04b_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4, True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "parent", True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_6, "tree", True)
        local_t2p_l864_9b48ecaf9c_7 = value_7
        value_9 = local_t2p_l864_9b48ecaf9c_7
        value_10 = "import"
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
        value_12 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_9, value_11, True)
        local_t2p_l865_9958778c42_12 = value_12
        value_14 = local_t2p_l864_9b48ecaf9c_7
        value_15 = local_t2p_l865_9958778c42_12
        value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_14, value_15, True)
        local_t2p_l866_cb98f1d38d_16 = value_16
        value_18 = local_t2p_l866_cb98f1d38d_16
        value_19 = local_t2p_l864_9b48ecaf9c_7
        value_20 = local_t2p_l865_9958778c42_12
        value_21 = local_t2p_l863_185c50f04b_1
        value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_21, True)
        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_22, "options", True)
        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_23, "name", True)
        value_25 = _Cell(value_24)
        value_26 = local_t2p_l863_185c50f04b_1
        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_26, True)
        value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_27, "getOuterStack", True)
        value_29 = _Cell(value_28)
        value_30 = _Vector([value_25, value_29], 2)
        local_t2p_l867_d5f4830ac0_30 = _Cell(value_30)
        value_32 = local_t2p_l867_d5f4830ac0_30
        value_33 = value_32
        value_34 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_18, value_19, value_20, value_33, True)
        value_35 = value_34
        value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_35, True)
        value_37 = local_t2p_l863_185c50f04b_1
        value_38 = local_t2p_l862_a313879781_0
        value_39 = _Cell(value_38)
        def value_40(capture0):
            def invoke(argument1):
                return unit_40369aa6799f.fn_vendor_loader_src_config_entry_ts_t2p_as_99c3132476(state, capture0, _Cell(argument1))
            def clone():
                value_41 = capture0._value if not capture0._state else capture0.get()
                value_42 = _Cell(value_41)
                return value_40(value_42)
            return _Function(unit_40369aa6799f.fn_vendor_loader_src_config_entry_ts_t2p_as_99c3132476, invoke, clone, state._function_code(unit_40369aa6799f.fn_vendor_loader_src_config_entry_ts_t2p_as_99c3132476), (state, capture0,))
        value_43 = value_40(value_39)
        value_44 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_37, value_43, True)
        return None
    except _Return as returned:
        return returned.value
