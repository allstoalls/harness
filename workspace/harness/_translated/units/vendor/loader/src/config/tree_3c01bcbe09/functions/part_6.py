# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_tree_ts_parseNo_ae9534b261 = False
def fn_vendor_loader_src_config_tree_ts_parseNo_ae9534b261(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_tree_ts_parseNo_ae9534b261"
    if not _by_value:
        local_t2p_l4_683efe3e44_3 = local_t2p_l4_683efe3e44_3._value if not local_t2p_l4_683efe3e44_3._state else local_t2p_l4_683efe3e44_3.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_parseNo_ae9534b261, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_e6652cdee45c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_tree_ts_parseNo_ae9534b261:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_7 as unit_e6652cdee45c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_tree_ts_parseNo_ae9534b261 = True
    try:
        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "first", False, True)
        local_t2p_l5_b0cb50bf84_5 = value_5
        value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "hints", False, True)
        local_t2p_l6_67104717c4_7 = value_7
        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "match", False, True)
        local_t2p_l7_cf2c831fd4_9 = value_9
        value_11 = local_t2p_l4_683efe3e44_3
        local_t2p_l8_73d7c64049_11 = value_11
        value_13 = local_t2p_l8_73d7c64049_11
        value_14 = value_13.tag
        value_15 = value_14 == 0
        value_16 = value_15
        if not value_15:
            value_17 = local_t2p_l8_73d7c64049_11
            value_18 = value_17.tag
            value_19 = value_18 == 1
            value_16 = value_19
        if value_16:
            value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_20 = value_21
        else:
            value_22 = local_t2p_l8_73d7c64049_11
            value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_22, "code", True)
            value_20 = value_23
        value_24 = value_20
        value_25 = "ERR_MODULE_NOT_FOUND"
        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
        value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_24, value_26, True)
        value_28 = not (value_27)
        value_29 = value_28
        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_29,))
        local_t2p_l9_48b1474cb7_30 = value_30
        value_32 = local_t2p_l9_48b1474cb7_30
        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_32, True)
        if value_33:
            value_35 = local_t2p_l9_48b1474cb7_30
            value_34 = value_35
        else:
            value_36 = local_t2p_l4_683efe3e44_3
            value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_36, "message", True)
            value_38 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTypeof_133334____fcc7812e26(state, value_37, True)
            value_39 = value_38
            value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
            value_41 = "string"
            value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
            value_43 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_40, value_42, True)
            value_44 = not (value_43)
            value_45 = value_44
            value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_45,))
            value_34 = value_46
        value_47 = value_34
        value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_47, True)
        if value_48:
            value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            raise _Return(value_49)
        else:
            pass
        value_50 = local_t2p_l4_683efe3e44_3
        value_51 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_50, "message", True)
        local_t2p_l10_bfb1783f2d_51 = value_51
        value_53 = local_t2p_l10_bfb1783f2d_51
        value_54 = "split"
        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_54,))
        value_56 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_53, value_55, True)
        local_t2p_l11_3de17e38ad_56 = value_56
        value_58 = local_t2p_l10_bfb1783f2d_51
        value_59 = local_t2p_l11_3de17e38ad_56
        value_60 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_58, value_59, True)
        local_t2p_l12_ce5cecb714_60 = value_60
        value_62 = local_t2p_l12_ce5cecb714_60
        value_63 = local_t2p_l10_bfb1783f2d_51
        value_64 = local_t2p_l11_3de17e38ad_56
        value_65 = "\n"
        value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_65,))
        value_67 = _Cell(value_66)
        value_68 = _Vector([value_67], 1)
        local_t2p_l13_7c5e0b83ce_68 = _Cell(value_68)
        value_70 = local_t2p_l13_7c5e0b83ce_68
        value_71 = value_70
        value_72 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_62, value_63, value_64, value_71, True)
        value_73 = value_72
        value_74 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArrayOf_401150____0f13aff472(state, value_73, True)
        local_t2p_l14_1e0578a88a_74 = value_74
        value_76 = local_t2p_l5_b0cb50bf84_5
        local_t2p_l15_c11a0aeb31_76 = _Cell(None, False)
        value_78 = None
        try:
            try:
                value_80 = local_t2p_l14_1e0578a88a_74
                value_81 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureGet_401980___579aabc087(state, value_80, 0.0, True)
                local_t2p_l15_c11a0aeb31_76._value = value_81
                local_t2p_l15_c11a0aeb31_76._state = 0
            except _Thrown as value_79:
                if value_79.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l16_0ee134e0ea_81 = _Cell(value_79.value)
                    value_83 = None
                    try:
                        try:
                            def value_85():
                                nonlocal local_t2p_l4_683efe3e44_3
                                value_86 = None
                                try:
                                    try:
                                        value_88 = local_t2p_l14_1e0578a88a_74
                                        value_89 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_88, True)
                                    except _Thrown as value_87:
                                        if value_87.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l17_abcbcd630c_89 = _Cell(value_87.value)
                                        else:
                                            raise
                                except BaseException as value_87:
                                    value_86 = value_87
                                if not isinstance(value_86, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_86):
                                            pass
                                    except BaseException as value_87:
                                        value_86 = value_87
                                if value_86 is not None:
                                    raise value_86
                            value_85()
                        except _Thrown as value_84:
                            if value_84.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l18_8601e4b9fd_90 = _Cell(value_84.value)
                            else:
                                raise
                    except BaseException as value_84:
                        value_83 = value_84
                    if not isinstance(value_83, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_83):
                                pass
                        except BaseException as value_84:
                            value_83 = value_84
                    if value_83 is not None:
                        raise value_83
                    value_92 = local_t2p_l16_0ee134e0ea_81._value if not local_t2p_l16_0ee134e0ea_81._state else local_t2p_l16_0ee134e0ea_81.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_92, True)
                else:
                    raise
        except BaseException as value_79:
            value_78 = value_79
        if not isinstance(value_78, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_78):
                    pass
            except BaseException as value_79:
                value_78 = value_79
        if value_78 is not None:
            raise value_78
        value_93 = local_t2p_l15_c11a0aeb31_76._value if not local_t2p_l15_c11a0aeb31_76._state else local_t2p_l15_c11a0aeb31_76.get()
        value_94 = value_93
        value_95 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_76, value_94, True)
        value_96 = local_t2p_l6_67104717c4_7
        local_t2p_l19_4c1a73dcb3_96 = _Cell(None, False)
        value_98 = None
        try:
            try:
                value_100 = local_t2p_l14_1e0578a88a_74
                value_101 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureRest_402426__ae83f8b141(state, value_100, 1.0, True)
                local_t2p_l19_4c1a73dcb3_96._value = value_101
                local_t2p_l19_4c1a73dcb3_96._state = 0
            except _Thrown as value_99:
                if value_99.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l20_414de710bd_101 = _Cell(value_99.value)
                    value_103 = None
                    try:
                        try:
                            def value_105():
                                nonlocal local_t2p_l4_683efe3e44_3
                                value_106 = None
                                try:
                                    try:
                                        value_108 = local_t2p_l14_1e0578a88a_74
                                        value_109 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_403239_28bf4dc6de(state, value_108, True)
                                    except _Thrown as value_107:
                                        if value_107.type_key == "_exception_e18b50ad06c684":
                                            local_t2p_l21_5df930dc86_109 = _Cell(value_107.value)
                                        else:
                                            raise
                                except BaseException as value_107:
                                    value_106 = value_107
                                if not isinstance(value_106, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_106):
                                            pass
                                    except BaseException as value_107:
                                        value_106 = value_107
                                if value_106 is not None:
                                    raise value_106
                            value_105()
                        except _Thrown as value_104:
                            if value_104.type_key == "_exception_e18b50ad06c684":
                                local_t2p_l22_ac72df1520_110 = _Cell(value_104.value)
                            else:
                                raise
                    except BaseException as value_104:
                        value_103 = value_104
                    if not isinstance(value_103, (_Exit, _Abort)):
                        try:
                            with _Unwinding(state, value_103):
                                pass
                        except BaseException as value_104:
                            value_103 = value_104
                    if value_103 is not None:
                        raise value_103
                    value_112 = local_t2p_l20_414de710bd_101._value if not local_t2p_l20_414de710bd_101._state else local_t2p_l20_414de710bd_101.get()
                    raise _Thrown("_exception_e18b50ad06c684", value_112, True)
                else:
                    raise
        except BaseException as value_99:
            value_98 = value_99
        if not isinstance(value_98, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_98):
                    pass
            except BaseException as value_99:
                value_98 = value_99
        if value_98 is not None:
            raise value_98
        value_113 = local_t2p_l19_4c1a73dcb3_96._value if not local_t2p_l19_4c1a73dcb3_96._state else local_t2p_l19_4c1a73dcb3_96.get()
        value_114 = value_113
        value_115 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_96, value_114, True)
        value_116 = local_t2p_l14_1e0578a88a_74
        value_117 = unit_73e301235121.fn_t2p_rt_core_ts_jsDestructureFinish_40290_ccf01f8cd9(state, value_116, 2.0, True)
        value_118 = local_t2p_l7_cf2c831fd4_9
        value_119 = local_t2p_l5_b0cb50bf84_5
        value_120 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_119, True)
        local_t2p_l23_70c7383ef8_120 = value_120
        value_122 = local_t2p_l23_70c7383ef8_120
        value_123 = "match"
        value_124 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_123,))
        value_125 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_122, value_124, True)
        local_t2p_l24_80c640f929_125 = value_125
        value_127 = local_t2p_l23_70c7383ef8_120
        value_128 = local_t2p_l24_80c640f929_125
        value_129 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_127, value_128, True)
        local_t2p_l25_e68f9c066f_129 = value_129
        value_131 = local_t2p_l25_e68f9c066f_129
        value_132 = local_t2p_l23_70c7383ef8_120
        value_133 = local_t2p_l24_80c640f929_125
        value_134 = unit_e6652cdee45c.fn_t2p_rt_regexp_ts_jsRegExpLiteral_47908___defc0b8574(state, "/^(Cannot find (?:module|package) '.*') imported from (.*)$/", True)
        value_135 = _Cell(value_134)
        value_136 = _Vector([value_135], 1)
        local_t2p_l26_3953cfda15_136 = _Cell(value_136)
        value_138 = local_t2p_l26_3953cfda15_136
        value_139 = value_138
        value_140 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_131, value_132, value_133, value_139, True)
        value_141 = value_140
        value_142 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_118, value_141, True)
        value_143 = local_t2p_l7_cf2c831fd4_9
        value_144 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_143, True)
        value_145 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_144, True)
        if value_145:
            value_146 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
            local_t2p_l27_bbe1d21ecf_146 = value_146
            value_148 = local_t2p_l27_bbe1d21ecf_146
            value_149 = local_t2p_l7_cf2c831fd4_9
            value_150 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_149, True)
            value_151 = 1.0
            value_152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_151,))
            value_153 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_150, value_152, True)
            value_154 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_148, "description", value_153, True)
            value_155 = local_t2p_l27_bbe1d21ecf_146
            value_156 = local_t2p_l7_cf2c831fd4_9
            value_157 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_156, True)
            value_158 = 2.0
            value_159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_158,))
            value_160 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsGetKey_358758____d3e7ff3efc(state, value_157, value_159, True)
            value_161 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_155, "parent", value_160, True)
            value_162 = local_t2p_l27_bbe1d21ecf_146
            value_163 = local_t2p_l6_67104717c4_7
            value_164 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_163, True)
            value_165 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_162, "hints", value_164, True)
            value_166 = local_t2p_l27_bbe1d21ecf_146
            value_167 = value_166
            raise _Return(value_167)
        else:
            pass
        value_168 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_168)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_con_96c092a1af = False
def fn_vendor_loader_src_config_tree_ts_t2p_con_96c092a1af(state, local_t2p_l82_620cd159b2_0, local_t2p_l83_8862fa430a_1, local_t2p_l84_b80febd6a6_2, local_t2p_l85_d19e62c43f_3, local_t2p_l86_e42fdd540d_4, _by_value=False):
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_con_96c092a1af"
    if not _by_value:
        local_t2p_l82_620cd159b2_0 = local_t2p_l82_620cd159b2_0._value if not local_t2p_l82_620cd159b2_0._state else local_t2p_l82_620cd159b2_0.get()
        local_t2p_l83_8862fa430a_1 = local_t2p_l83_8862fa430a_1._value if not local_t2p_l83_8862fa430a_1._state else local_t2p_l83_8862fa430a_1.get()
        local_t2p_l84_b80febd6a6_2 = local_t2p_l84_b80febd6a6_2._value if not local_t2p_l84_b80febd6a6_2._state else local_t2p_l84_b80febd6a6_2.get()
        local_t2p_l85_d19e62c43f_3 = local_t2p_l85_d19e62c43f_3._value if not local_t2p_l85_d19e62c43f_3._state else local_t2p_l85_d19e62c43f_3.get()
        local_t2p_l86_e42fdd540d_4 = local_t2p_l86_e42fdd540d_4._value if not local_t2p_l86_e42fdd540d_4._state else local_t2p_l86_e42fdd540d_4.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_con_96c092a1af, unit_4ff413ae5149, unit_51fda80c043a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_con_96c092a1af:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_d as unit_4ff413ae5149
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_con_96c092a1af = True
    try:
        value_6 = local_t2p_l82_620cd159b2_0
        value_7 = _Cell(value_6)
        value_8 = local_t2p_l84_b80febd6a6_2
        value_9 = local_t2p_l83_8862fa430a_1
        value_10 = local_t2p_l85_d19e62c43f_3
        value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_10, 0.0, True)
        value_12 = local_t2p_l85_d19e62c43f_3
        value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_12, 1.0, True)
        value_14 = local_t2p_l86_e42fdd540d_4
        value_15 = unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_cto_545d8c10fa(state, value_7, value_8, value_9, value_11, value_13, value_14, True)
        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_16
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_64fc5146a5 = False
def fn_vendor_loader_src_config_tree_ts_t2p_gen_64fc5146a5(state, local_t2p_l108_d9cd7b3475_0, local_t2p_l109_9cb708f1bd_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_gen_64fc5146a5"
    if not _by_value:
        local_t2p_l108_d9cd7b3475_0 = local_t2p_l108_d9cd7b3475_0._value if not local_t2p_l108_d9cd7b3475_0._state else local_t2p_l108_d9cd7b3475_0.get()
        local_t2p_l109_9cb708f1bd_1 = local_t2p_l109_9cb708f1bd_1._value if not local_t2p_l109_9cb708f1bd_1._state else local_t2p_l109_9cb708f1bd_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_64fc5146a5, unit_0562ff66fac8, unit_4ff413ae5149, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_64fc5146a5:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_7 as unit_0562ff66fac8
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_d as unit_4ff413ae5149
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_64fc5146a5 = True
    try:
        value_3 = local_t2p_l109_9cb708f1bd_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_3, True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_4, True)
        if value_5:
            value_6 = local_t2p_l109_9cb708f1bd_1
            value_7 = local_t2p_l108_d9cd7b3475_0
            value_8 = _Cell(value_7)
            def value_9(capture0):
                def invoke(argument1):
                    return unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_gen_22d62ed4da(state, capture0, _Cell(argument1))
                def clone():
                    value_10 = capture0._value if not capture0._state else capture0.get()
                    value_11 = _Cell(value_10)
                    return value_9(value_11)
                return _Function(unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_gen_22d62ed4da, invoke, clone, state._function_code(unit_4ff413ae5149.fn_vendor_loader_src_config_tree_ts_t2p_gen_22d62ed4da), (state, capture0,))
            value_12 = value_9(value_8)
            value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_6, value_12, True)
        else:
            value_14 = local_t2p_l109_9cb708f1bd_1
            value_15 = local_t2p_l108_d9cd7b3475_0
            value_16 = _Cell(value_15)
            def value_17(capture0):
                def invoke(argument1):
                    return unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_gen_bc42924ce3(state, capture0, _Cell(argument1))
                def clone():
                    value_18 = capture0._value if not capture0._state else capture0.get()
                    value_19 = _Cell(value_18)
                    return value_17(value_19)
                return _Function(unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_gen_bc42924ce3, invoke, clone, state._function_code(unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_gen_bc42924ce3), (state, capture0,))
            value_20 = value_17(value_16)
            value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_20, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_756264575d = False
def fn_vendor_loader_src_config_tree_ts_t2p_gen_756264575d(state, local_t2p_l110_ea352cdc7a_0, local_t2p_l111_90fcc95819_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_gen_756264575d"
    if not _by_value:
        local_t2p_l110_ea352cdc7a_0 = local_t2p_l110_ea352cdc7a_0._value if not local_t2p_l110_ea352cdc7a_0._state else local_t2p_l110_ea352cdc7a_0.get()
        local_t2p_l111_90fcc95819_1 = local_t2p_l111_90fcc95819_1._value if not local_t2p_l111_90fcc95819_1._state else local_t2p_l111_90fcc95819_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_756264575d, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_756264575d:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_gen_756264575d = True
    try:
        value_3 = local_t2p_l111_90fcc95819_1
        value_4 = local_t2p_l111_90fcc95819_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "entry_3582", True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "subtree", True)
        value_7 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_6, True)
        value_8 = not (value_7)
        value_9 = value_8
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_9,))
        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_10, True)
        value_12 = local_t2p_l111_90fcc95819_1
        value_13 = local_t2p_l110_ea352cdc7a_0
        value_14 = _Cell(value_13)
        def value_15(capture0):
            def invoke(argument1):
                return fn_vendor_loader_src_config_tree_ts_t2p_gen_64fc5146a5(state, capture0, _Cell(argument1))
            def clone():
                value_16 = capture0._value if not capture0._state else capture0.get()
                value_17 = _Cell(value_16)
                return value_15(value_17)
            return _Function(fn_vendor_loader_src_config_tree_ts_t2p_gen_64fc5146a5, invoke, clone, state._function_code(fn_vendor_loader_src_config_tree_ts_t2p_gen_64fc5146a5), (state, capture0,))
        value_18 = value_15(value_14)
        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_18, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_25f97b8301 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_25f97b8301(state, local_t2p_l379_bc5cb47596_0, local_t2p_l380_2a14d53fa9_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_25f97b8301"
    if not _by_value:
        local_t2p_l379_bc5cb47596_0 = local_t2p_l379_bc5cb47596_0._value if not local_t2p_l379_bc5cb47596_0._state else local_t2p_l379_bc5cb47596_0.get()
        local_t2p_l380_2a14d53fa9_1 = local_t2p_l380_2a14d53fa9_1._value if not local_t2p_l380_2a14d53fa9_1._state else local_t2p_l380_2a14d53fa9_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_25f97b8301, unit_0562ff66fac8, unit_232313f05355, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_25f97b8301:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_7 as unit_0562ff66fac8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_25f97b8301 = True
    try:
        value_3 = local_t2p_l380_2a14d53fa9_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_3, "entry_6397", True)
        value_5 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_4, "parent", True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "tree", True)
        local_t2p_l381_1f63369ed3_6 = value_6
        value_8 = local_t2p_l381_1f63369ed3_6
        value_9 = "commit"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_8, value_10, True)
        local_t2p_l382_eec980ca0d_11 = value_11
        value_13 = local_t2p_l381_1f63369ed3_6
        value_14 = local_t2p_l382_eec980ca0d_11
        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_13, value_14, True)
        local_t2p_l383_c3ad26a57c_15 = value_15
        value_17 = local_t2p_l383_c3ad26a57c_15
        value_18 = local_t2p_l381_1f63369ed3_6
        value_19 = local_t2p_l382_eec980ca0d_11
        value_20 = unit_232313f05355.fn_t2p_rt_core_ts_jsObjectNew_21134____b62172c965(state)
        local_t2p_l384_0b8bfe78f7_20 = value_20
        value_22 = local_t2p_l384_0b8bfe78f7_20
        value_23 = local_t2p_l380_2a14d53fa9_1
        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_23, "legacy_6464", True)
        value_25 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_24, "id", True)
        value_26 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_22, "id", value_25, True)
        value_27 = local_t2p_l384_0b8bfe78f7_20
        value_28 = local_t2p_l380_2a14d53fa9_1
        value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_28, "entry_6397", True)
        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_29, "parent", True)
        value_31 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_27, "group", value_30, True)
        value_32 = local_t2p_l384_0b8bfe78f7_20
        value_33 = local_t2p_l380_2a14d53fa9_1
        value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_33, "entry_6397", True)
        value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_34, "options", True)
        value_36 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefine_36480____826aa52395(state, value_32, "options", value_35, True)
        value_37 = local_t2p_l384_0b8bfe78f7_20
        value_38 = value_37
        value_39 = _Cell(value_38)
        value_40 = _Vector([value_39], 1)
        local_t2p_l385_56d5c46ce1_40 = _Cell(value_40)
        value_42 = local_t2p_l385_56d5c46ce1_40
        value_43 = value_42
        value_44 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_17, value_18, value_19, value_43, True)
        value_45 = value_44
        value_46 = local_t2p_l380_2a14d53fa9_1
        value_47 = local_t2p_l379_bc5cb47596_0
        value_48 = _Cell(value_47)
        def value_49(capture0):
            def invoke(argument1):
                return unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_asy_c639bdd040(state, capture0, _Cell(argument1))
            def clone():
                value_50 = capture0._value if not capture0._state else capture0.get()
                value_51 = _Cell(value_50)
                return value_49(value_51)
            return _Function(unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_asy_c639bdd040, invoke, clone, state._function_code(unit_0562ff66fac8.fn_vendor_loader_src_config_tree_ts_t2p_asy_c639bdd040), (state, capture0,))
        value_52 = value_49(value_48)
        value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_46, value_52, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ca860aa6c3 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_ca860aa6c3(state, local_t2p_l404_5f22ac6c13_0, local_t2p_l405_1e5446f27f_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_ca860aa6c3"
    if not _by_value:
        local_t2p_l404_5f22ac6c13_0 = local_t2p_l404_5f22ac6c13_0._value if not local_t2p_l404_5f22ac6c13_0._state else local_t2p_l404_5f22ac6c13_0.get()
        local_t2p_l405_1e5446f27f_1 = local_t2p_l405_1e5446f27f_1._value if not local_t2p_l405_1e5446f27f_1._state else local_t2p_l405_1e5446f27f_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ca860aa6c3, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f30d94d6f390
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ca860aa6c3:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_5 as unit_f30d94d6f390
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ca860aa6c3 = True
    try:
        value_3 = local_t2p_l405_1e5446f27f_1
        value_4 = local_t2p_l405_1e5446f27f_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "entry_6397", True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "parent", True)
        value_7 = local_t2p_l405_1e5446f27f_1
        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_7, "source_6432", True)
        value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_6, value_8, True)
        value_10 = value_9
        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_10,))
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_11, True)
        if value_12:
            value_14 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "undefined", True, True)
            value_13 = value_14
        else:
            value_15 = local_t2p_l405_1e5446f27f_1
            value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_15, "source_6432", True)
            value_13 = value_16
        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_13, True)
        value_18 = local_t2p_l405_1e5446f27f_1
        value_19 = local_t2p_l404_5f22ac6c13_0
        value_20 = _Cell(value_19)
        def value_21(capture0):
            def invoke(argument1):
                return unit_f30d94d6f390.fn_vendor_loader_src_config_tree_ts_t2p_asy_f4eef00b30(state, capture0, _Cell(argument1))
            def clone():
                value_22 = capture0._value if not capture0._state else capture0.get()
                value_23 = _Cell(value_22)
                return value_21(value_23)
            return _Function(unit_f30d94d6f390.fn_vendor_loader_src_config_tree_ts_t2p_asy_f4eef00b30, invoke, clone, state._function_code(unit_f30d94d6f390.fn_vendor_loader_src_config_tree_ts_t2p_asy_f4eef00b30), (state, capture0,))
        value_24 = value_21(value_20)
        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_18, value_24, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_e6908cdc8e = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_e6908cdc8e(state, local_t2p_l427_7597dba74e_0, local_t2p_l428_bb839307d8_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_e6908cdc8e"
    if not _by_value:
        local_t2p_l427_7597dba74e_0 = local_t2p_l427_7597dba74e_0._value if not local_t2p_l427_7597dba74e_0._state else local_t2p_l427_7597dba74e_0.get()
        local_t2p_l428_bb839307d8_1 = local_t2p_l428_bb839307d8_1._value if not local_t2p_l428_bb839307d8_1._state else local_t2p_l428_bb839307d8_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_e6908cdc8e, unit_015e0cf98f5c, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_e6908cdc8e:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_a as unit_015e0cf98f5c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_e6908cdc8e = True
    try:
        value_3 = local_t2p_l428_bb839307d8_1
        value_4 = local_t2p_l428_bb839307d8_1
        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_4, "member_7278", True)
        value_6 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_5, "subgroup", True)
        local_t2p_l429_566fb868c4_6 = value_6
        value_8 = local_t2p_l429_566fb868c4_6
        value_9 = value_8.tag
        value_10 = value_9 == 0
        value_11 = value_10
        if not value_10:
            value_12 = local_t2p_l429_566fb868c4_6
            value_13 = value_12.tag
            value_14 = value_13 == 1
            value_11 = value_14
        if value_11:
            value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            value_15 = value_16
        else:
            value_17 = local_t2p_l429_566fb868c4_6
            value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_17, "tree", True)
            value_15 = value_18
        value_19 = value_15
        value_20 = local_t2p_l428_bb839307d8_1
        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_20, "source_6432", True)
        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_21, "tree", True)
        value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_19, value_22, True)
        value_24 = value_23
        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_24,))
        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_25, True)
        value_27 = local_t2p_l428_bb839307d8_1
        value_28 = local_t2p_l427_7597dba74e_0
        value_29 = _Cell(value_28)
        def value_30(capture0):
            def invoke(argument1):
                return unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_asy_393cca73c6(state, capture0, _Cell(argument1))
            def clone():
                value_31 = capture0._value if not capture0._state else capture0.get()
                value_32 = _Cell(value_31)
                return value_30(value_32)
            return _Function(unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_asy_393cca73c6, invoke, clone, state._function_code(unit_015e0cf98f5c.fn_vendor_loader_src_config_tree_ts_t2p_asy_393cca73c6), (state, capture0,))
        value_33 = value_30(value_29)
        value_34 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_27, value_33, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5816169728 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_5816169728(state, local_t2p_l517_0d317d136f_0, local_t2p_l518_0660c091ee_1, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_5816169728"
    if not _by_value:
        local_t2p_l517_0d317d136f_0 = local_t2p_l517_0d317d136f_0._value if not local_t2p_l517_0d317d136f_0._state else local_t2p_l517_0d317d136f_0.get()
        local_t2p_l518_0660c091ee_1 = local_t2p_l518_0660c091ee_1._value if not local_t2p_l518_0660c091ee_1._state else local_t2p_l518_0660c091ee_1.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5816169728, unit_285ef597c7ac, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5816169728:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_8 as unit_285ef597c7ac
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_5816169728 = True
    try:
        value_3 = local_t2p_l518_0660c091ee_1
        value_4 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_3, "target_6693", "target", False, True)
        value_5 = local_t2p_l518_0660c091ee_1
        value_6 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_5, "moved_6740", "moved", False, True)
        value_7 = local_t2p_l518_0660c091ee_1
        value_8 = local_t2p_l517_0d317d136f_0
        value_9 = _Cell(value_8)
        def value_10(capture0):
            def invoke(argument1):
                return unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_bbc649de31(state, capture0, _Cell(argument1))
            def clone():
                value_11 = capture0._value if not capture0._state else capture0.get()
                value_12 = _Cell(value_11)
                return value_10(value_12)
            return _Function(unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_bbc649de31, invoke, clone, state._function_code(unit_285ef597c7ac.fn_vendor_loader_src_config_tree_ts_t2p_asy_bbc649de31), (state, capture0,))
        value_13 = value_10(value_9)
        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_13, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_36b102864d = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_36b102864d(state, local_t2p_l678_6c87c6a3ff_0, local_t2p_l679_59386d15de_1, local_t2p_l680_60d4bff0cf_2, local_t2p_l681_68a5fc9c41_3, local_t2p_l682_ba80ab6d2f_4, local_t2p_l683_80b808841d_5, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_36b102864d"
    if not _by_value:
        local_t2p_l678_6c87c6a3ff_0 = local_t2p_l678_6c87c6a3ff_0._value if not local_t2p_l678_6c87c6a3ff_0._state else local_t2p_l678_6c87c6a3ff_0.get()
        local_t2p_l679_59386d15de_1 = local_t2p_l679_59386d15de_1._value if not local_t2p_l679_59386d15de_1._state else local_t2p_l679_59386d15de_1.get()
        local_t2p_l680_60d4bff0cf_2 = local_t2p_l680_60d4bff0cf_2._value if not local_t2p_l680_60d4bff0cf_2._state else local_t2p_l680_60d4bff0cf_2.get()
        local_t2p_l681_68a5fc9c41_3 = local_t2p_l681_68a5fc9c41_3._value if not local_t2p_l681_68a5fc9c41_3._state else local_t2p_l681_68a5fc9c41_3.get()
        local_t2p_l682_ba80ab6d2f_4 = local_t2p_l682_ba80ab6d2f_4._value if not local_t2p_l682_ba80ab6d2f_4._state else local_t2p_l682_ba80ab6d2f_4.get()
        local_t2p_l683_80b808841d_5 = local_t2p_l683_80b808841d_5._value if not local_t2p_l683_80b808841d_5._state else local_t2p_l683_80b808841d_5.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_36b102864d, unit_02e8c38ac988, unit_a28d0c353178, unit_a3f5c78ce292, unit_d8d0bbb06088, unit_ebc3f4144a38
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_36b102864d:
        from harness._translated.units.vendor.loader.src.config import tree_3c01bcbe09 as unit_02e8c38ac988
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_4 as unit_ebc3f4144a38
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_36b102864d = True
    try:
        value_7 = state.global_vendor_loader_src_config_tree_ts_t2p_mod_8c1547b360
        value_7 = value_7._value if not value_7._state else value_7.get()
        value_8 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeDep_ffa42ab824(state, value_7, "vendor/loader/src/config/tree.ts", True)
        value_9 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_8, "url", True)
        local_t2p_l684_6b13b4dad6_9 = value_9
        value_11 = local_t2p_l680_60d4bff0cf_2
        value_12 = local_t2p_l684_6b13b4dad6_9
        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_11, value_12, True)
        value_14 = local_t2p_l684_6b13b4dad6_9
        value_15 = value_14
        value_16 = value_15
        value_17 = local_t2p_l683_80b808841d_5
        value_18 = local_t2p_l678_6c87c6a3ff_0
        value_19 = _Cell(value_18)
        value_20 = local_t2p_l679_59386d15de_1
        value_21 = _Cell(value_20)
        value_22 = local_t2p_l680_60d4bff0cf_2
        value_23 = _Cell(value_22)
        value_24 = local_t2p_l681_68a5fc9c41_3
        value_25 = _Cell(value_24)
        value_26 = local_t2p_l682_ba80ab6d2f_4
        value_27 = _Cell(value_26)
        def value_28(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5):
                return unit_ebc3f4144a38.fn_vendor_loader_src_config_tree_ts_t2p_asy_6659802f1d(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
            def clone():
                value_29 = capture0._value if not capture0._state else capture0.get()
                value_30 = _storage._copy_e18b50ad06c684(value_29, True)
                value_31 = _Cell(value_30)
                value_32 = capture1._value if not capture1._state else capture1.get()
                value_33 = _Cell(value_32)
                value_34 = capture2._value if not capture2._state else capture2.get()
                value_35 = _Cell(value_34)
                value_36 = capture3._value if not capture3._state else capture3.get()
                value_37 = _Cell(value_36)
                value_38 = capture4._value if not capture4._state else capture4.get()
                value_39 = _Cell(value_38)
                return value_28(value_31, value_33, value_35, value_37, value_39)
            return _Function(unit_ebc3f4144a38.fn_vendor_loader_src_config_tree_ts_t2p_asy_6659802f1d, invoke, clone, state._function_code(unit_ebc3f4144a38.fn_vendor_loader_src_config_tree_ts_t2p_asy_6659802f1d), (state, capture0, capture1, capture2, capture3, capture4,))
        value_40 = value_28(value_19, value_21, value_23, value_25, value_27)
        value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_17, value_40, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ec2d7f39bf = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_ec2d7f39bf(state, local_t2p_l809_89e6ac0d34_0, local_t2p_l810_81e3dd0f30_1, local_t2p_l811_dbc73851c1_2, local_t2p_l812_8be75d12a9_3, local_t2p_l813_c80be2be52_4, local_t2p_l814_96e50a172b_5, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_ec2d7f39bf"
    if not _by_value:
        local_t2p_l809_89e6ac0d34_0 = local_t2p_l809_89e6ac0d34_0._value if not local_t2p_l809_89e6ac0d34_0._state else local_t2p_l809_89e6ac0d34_0.get()
        local_t2p_l810_81e3dd0f30_1 = local_t2p_l810_81e3dd0f30_1._value if not local_t2p_l810_81e3dd0f30_1._state else local_t2p_l810_81e3dd0f30_1.get()
        local_t2p_l811_dbc73851c1_2 = local_t2p_l811_dbc73851c1_2._value if not local_t2p_l811_dbc73851c1_2._state else local_t2p_l811_dbc73851c1_2.get()
        local_t2p_l812_8be75d12a9_3 = local_t2p_l812_8be75d12a9_3._value if not local_t2p_l812_8be75d12a9_3._state else local_t2p_l812_8be75d12a9_3.get()
        local_t2p_l813_c80be2be52_4 = local_t2p_l813_c80be2be52_4._value if not local_t2p_l813_c80be2be52_4._state else local_t2p_l813_c80be2be52_4.get()
        local_t2p_l814_96e50a172b_5 = local_t2p_l814_96e50a172b_5._value if not local_t2p_l814_96e50a172b_5._state else local_t2p_l814_96e50a172b_5.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ec2d7f39bf, unit_51fda80c043a, unit_7b3fe7ddb961, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_ebc3f4144a38
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ec2d7f39bf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_4 as unit_ebc3f4144a38
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_ec2d7f39bf = True
    try:
        value_7 = local_t2p_l814_96e50a172b_5
        value_8 = local_t2p_l810_81e3dd0f30_1
        if value_8 is None:
            raise PortableFault(1, None)
        value_9 = value_8._value if not value_8._state else value_8.get()
        local_t2p_l815_2b5c5f8886_9 = value_9
        value_11 = local_t2p_l815_2b5c5f8886_9
        value_12 = "startsWith"
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
        value_14 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_11, value_13, True)
        local_t2p_l816_7a38bb7514_14 = value_14
        value_16 = local_t2p_l815_2b5c5f8886_9
        value_17 = local_t2p_l816_7a38bb7514_14
        value_18 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_16, value_17, True)
        local_t2p_l817_3c945fe32a_18 = value_18
        value_20 = local_t2p_l817_3c945fe32a_18
        value_21 = local_t2p_l815_2b5c5f8886_9
        value_22 = local_t2p_l816_7a38bb7514_14
        value_23 = "."
        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
        value_25 = _Cell(value_24)
        value_26 = _Vector([value_25], 1)
        local_t2p_l818_9c61db4393_26 = _Cell(value_26)
        value_28 = local_t2p_l818_9c61db4393_26
        value_29 = value_28
        value_30 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_20, value_21, value_22, value_29, True)
        value_31 = value_30
        value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_7, value_31, True)
        value_33 = local_t2p_l814_96e50a172b_5
        value_34 = local_t2p_l809_89e6ac0d34_0
        value_35 = _Cell(value_34)
        value_36 = local_t2p_l810_81e3dd0f30_1
        value_37 = _Cell(value_36)
        value_38 = local_t2p_l811_dbc73851c1_2
        value_39 = _Cell(value_38)
        value_40 = local_t2p_l812_8be75d12a9_3
        value_41 = _Cell(value_40)
        value_42 = local_t2p_l813_c80be2be52_4
        value_43 = _Cell(value_42)
        def value_44(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5):
                return unit_ebc3f4144a38.fn_vendor_loader_src_config_tree_ts_t2p_asy_e4dcf0c467(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
            def clone():
                value_45 = capture0._value if not capture0._state else capture0.get()
                value_46 = _storage._copy_e18b50ad06c684(value_45, True)
                value_47 = _Cell(value_46)
                value_48 = capture1._value if not capture1._state else capture1.get()
                value_49 = _Cell(value_48)
                value_50 = capture2._value if not capture2._state else capture2.get()
                value_51 = _Cell(value_50)
                value_52 = capture3._value if not capture3._state else capture3.get()
                value_53 = _Cell(value_52)
                value_54 = capture4._value if not capture4._state else capture4.get()
                value_55 = _Cell(value_54)
                return value_44(value_47, value_49, value_51, value_53, value_55)
            return _Function(unit_ebc3f4144a38.fn_vendor_loader_src_config_tree_ts_t2p_asy_e4dcf0c467, invoke, clone, state._function_code(unit_ebc3f4144a38.fn_vendor_loader_src_config_tree_ts_t2p_asy_e4dcf0c467), (state, capture0, capture1, capture2, capture3, capture4,))
        value_56 = value_44(value_35, value_37, value_39, value_41, value_43)
        value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_33, value_56, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b8a3540b72 = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_b8a3540b72(state, local_t2p_l825_ee2860b1a6_0, local_t2p_l826_eb84f48600_1, local_t2p_l827_cb9fe9de61_2, local_t2p_l828_23cbb029ff_3, local_t2p_l829_99e41982d7_4, local_t2p_l830_503ec3ddf1_5, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_b8a3540b72"
    if not _by_value:
        local_t2p_l825_ee2860b1a6_0 = local_t2p_l825_ee2860b1a6_0._value if not local_t2p_l825_ee2860b1a6_0._state else local_t2p_l825_ee2860b1a6_0.get()
        local_t2p_l826_eb84f48600_1 = local_t2p_l826_eb84f48600_1._value if not local_t2p_l826_eb84f48600_1._state else local_t2p_l826_eb84f48600_1.get()
        local_t2p_l827_cb9fe9de61_2 = local_t2p_l827_cb9fe9de61_2._value if not local_t2p_l827_cb9fe9de61_2._state else local_t2p_l827_cb9fe9de61_2.get()
        local_t2p_l828_23cbb029ff_3 = local_t2p_l828_23cbb029ff_3._value if not local_t2p_l828_23cbb029ff_3._state else local_t2p_l828_23cbb029ff_3.get()
        local_t2p_l829_99e41982d7_4 = local_t2p_l829_99e41982d7_4._value if not local_t2p_l829_99e41982d7_4._state else local_t2p_l829_99e41982d7_4.get()
        local_t2p_l830_503ec3ddf1_5 = local_t2p_l830_503ec3ddf1_5._value if not local_t2p_l830_503ec3ddf1_5._state else local_t2p_l830_503ec3ddf1_5.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b8a3540b72, unit_4389df72674e, unit_a28d0c353178, unit_a3f5c78ce292
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b8a3540b72:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_c as unit_4389df72674e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_b8a3540b72 = True
    try:
        value_7 = local_t2p_l830_503ec3ddf1_5
        value_8 = local_t2p_l830_503ec3ddf1_5
        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_8, True)
        value_10 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_9, "ctx", True)
        value_11 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_10, "loader", True)
        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsGet_39719____b1fcd3f88c(state, value_11, "internal", True)
        value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_7, value_12, True)
        value_14 = local_t2p_l830_503ec3ddf1_5
        value_15 = local_t2p_l825_ee2860b1a6_0
        value_16 = _Cell(value_15)
        value_17 = local_t2p_l826_eb84f48600_1
        value_18 = _Cell(value_17)
        value_19 = local_t2p_l827_cb9fe9de61_2
        value_20 = _Cell(value_19)
        value_21 = local_t2p_l828_23cbb029ff_3
        value_22 = _Cell(value_21)
        value_23 = local_t2p_l829_99e41982d7_4
        value_24 = _Cell(value_23)
        def value_25(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5):
                return unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_19bd77c034(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
            def clone():
                value_26 = capture0._value if not capture0._state else capture0.get()
                value_27 = _storage._copy_e18b50ad06c684(value_26, True)
                value_28 = _Cell(value_27)
                value_29 = capture1._value if not capture1._state else capture1.get()
                value_30 = _Cell(value_29)
                value_31 = capture2._value if not capture2._state else capture2.get()
                value_32 = _Cell(value_31)
                value_33 = capture3._value if not capture3._state else capture3.get()
                value_34 = _Cell(value_33)
                value_35 = capture4._value if not capture4._state else capture4.get()
                value_36 = _Cell(value_35)
                return value_25(value_28, value_30, value_32, value_34, value_36)
            return _Function(unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_19bd77c034, invoke, clone, state._function_code(unit_4389df72674e.fn_vendor_loader_src_config_tree_ts_t2p_asy_19bd77c034), (state, capture0, capture1, capture2, capture3, capture4,))
        value_37 = value_25(value_16, value_18, value_20, value_22, value_24)
        value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_37, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_382b4fa03d = False
def fn_vendor_loader_src_config_tree_ts_t2p_asy_382b4fa03d(state, local_t2p_l841_64d3f155f0_0, local_t2p_l842_6642327029_1, local_t2p_l843_fa5e63dcb0_2, local_t2p_l844_629c53ca5e_3, local_t2p_l845_203952d32f_4, local_t2p_l846_4f06959680_5, _by_value=False) -> None:
    "Generated function: fn_vendor_loader_src_config_tree_ts_t2p_asy_382b4fa03d"
    if not _by_value:
        local_t2p_l841_64d3f155f0_0 = local_t2p_l841_64d3f155f0_0._value if not local_t2p_l841_64d3f155f0_0._state else local_t2p_l841_64d3f155f0_0.get()
        local_t2p_l842_6642327029_1 = local_t2p_l842_6642327029_1._value if not local_t2p_l842_6642327029_1._state else local_t2p_l842_6642327029_1.get()
        local_t2p_l843_fa5e63dcb0_2 = local_t2p_l843_fa5e63dcb0_2._value if not local_t2p_l843_fa5e63dcb0_2._state else local_t2p_l843_fa5e63dcb0_2.get()
        local_t2p_l844_629c53ca5e_3 = local_t2p_l844_629c53ca5e_3._value if not local_t2p_l844_629c53ca5e_3._state else local_t2p_l844_629c53ca5e_3.get()
        local_t2p_l845_203952d32f_4 = local_t2p_l845_203952d32f_4._value if not local_t2p_l845_203952d32f_4._state else local_t2p_l845_203952d32f_4.get()
        local_t2p_l846_4f06959680_5 = local_t2p_l846_4f06959680_5._value if not local_t2p_l846_4f06959680_5._state else local_t2p_l846_4f06959680_5.get()
    global _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_382b4fa03d, unit_11f35dc89608, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_382b4fa03d:
        from harness._translated.units.vendor.loader.src.config.tree_3c01bcbe09.functions import part_3 as unit_11f35dc89608
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_tree_ts_t2p_asy_382b4fa03d = True
    try:
        value_7 = local_t2p_l846_4f06959680_5
        value_8 = local_t2p_l841_64d3f155f0_0
        value_9 = _Cell(value_8)
        value_10 = local_t2p_l842_6642327029_1
        value_11 = _Cell(value_10)
        value_12 = local_t2p_l843_fa5e63dcb0_2
        value_13 = _Cell(value_12)
        value_14 = local_t2p_l844_629c53ca5e_3
        value_15 = _Cell(value_14)
        value_16 = local_t2p_l845_203952d32f_4
        value_17 = _Cell(value_16)
        def value_18(capture0, capture1, capture2, capture3, capture4):
            def invoke(argument5):
                return unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_41cf0c70b1(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
            def clone():
                value_19 = capture0._value if not capture0._state else capture0.get()
                value_20 = _storage._copy_e18b50ad06c684(value_19, True)
                value_21 = _Cell(value_20)
                value_22 = capture1._value if not capture1._state else capture1.get()
                value_23 = _Cell(value_22)
                value_24 = capture2._value if not capture2._state else capture2.get()
                value_25 = _Cell(value_24)
                value_26 = capture3._value if not capture3._state else capture3.get()
                value_27 = _Cell(value_26)
                value_28 = capture4._value if not capture4._state else capture4.get()
                value_29 = _Cell(value_28)
                return value_18(value_21, value_23, value_25, value_27, value_29)
            return _Function(unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_41cf0c70b1, invoke, clone, state._function_code(unit_11f35dc89608.fn_vendor_loader_src_config_tree_ts_t2p_asy_41cf0c70b1), (state, capture0, capture1, capture2, capture3, capture4,))
        value_30 = value_18(value_9, value_11, value_13, value_15, value_17)
        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_30, True)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_vendor_loader_src_config_tree_ts_ModuleN_4517d3c338 = False
def fn_vendor_loader_src_config_tree_ts_ModuleN_4517d3c338(state):
    "Generated function: fn_vendor_loader_src_config_tree_ts_ModuleN_4517d3c338"
    global _linked_fn_vendor_loader_src_config_tree_ts_ModuleN_4517d3c338, unit_fa6768f26563
    if not _linked_fn_vendor_loader_src_config_tree_ts_ModuleN_4517d3c338:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_loader_src_config_tree_ts_ModuleN_4517d3c338 = True
    try:
        value_1 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "ModuleNotFoundError", True, True)
        return value_1
        return None
    except _Return as returned:
        return returned.value
