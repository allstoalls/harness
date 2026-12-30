# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _leave, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_store_lib_index_js_attac_bb8ace3b86 = False
def fn_packages_client_store_lib_index_js_attac_bb8ace3b86(state, local_t2p_l130_57da4bd172_0, local_t2p_l131_8161343142_1, local_t2p_l132_5f21fb8a24_2, local_t2p_l133_93c8fd8dd5_3, local_t2p_l134_a802cd0be7_4, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_attac_bb8ace3b86"
    if not _by_value:
        local_t2p_l133_93c8fd8dd5_3 = local_t2p_l133_93c8fd8dd5_3._value if not local_t2p_l133_93c8fd8dd5_3._state else local_t2p_l133_93c8fd8dd5_3.get()
        local_t2p_l134_a802cd0be7_4 = local_t2p_l134_a802cd0be7_4._value if not local_t2p_l134_a802cd0be7_4._state else local_t2p_l134_a802cd0be7_4.get()
    global _linked_fn_packages_client_store_lib_index_js_attac_bb8ace3b86, unit_51fda80c043a, unit_73e301235121, unit_7b3fe7ddb961, unit_8503b917afb1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn_packages_client_store_lib_index_js_attac_bb8ace3b86:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_7 as unit_8503b917afb1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_store_lib_index_js_attac_bb8ace3b86 = True
    try:
        value_6 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalTypeof__1d07083721(state, "localStorage", True, True)
        value_7 = value_6
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
        value_9 = "undefined"
        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
        value_11 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_8, value_10, True)
        value_12 = value_11
        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_13, True)
        if value_14:
            value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            raise _Return(value_15)
        else:
            pass
        value_16 = None
        try:
            try:
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, "raw", False, True)
                local_t2p_l135_096085a258_18 = value_18
                value_20 = local_t2p_l135_096085a258_18
                value_21 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "localStorage", True, True)
                local_t2p_l136_ae846fa7aa_21 = value_21
                value_23 = local_t2p_l136_ae846fa7aa_21
                value_24 = "getItem"
                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
                value_26 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_23, value_25, True)
                local_t2p_l137_81d478ef98_26 = value_26
                value_28 = local_t2p_l136_ae846fa7aa_21
                value_29 = local_t2p_l137_81d478ef98_26
                value_30 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_28, value_29, True)
                local_t2p_l138_ca7e7b6362_30 = value_30
                value_32 = local_t2p_l138_ca7e7b6362_30
                value_33 = local_t2p_l136_ae846fa7aa_21
                value_34 = local_t2p_l137_81d478ef98_26
                value_35 = local_t2p_l134_a802cd0be7_4
                value_36 = _Cell(value_35)
                value_37 = _Vector([value_36], 1)
                local_t2p_l139_5521bc3a57_37 = _Cell(value_37)
                value_39 = local_t2p_l139_5521bc3a57_37
                value_40 = value_39
                value_41 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_32, value_33, value_34, value_40, True)
                value_42 = value_41
                value_43 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_20, value_42, True)
                value_44 = local_t2p_l135_096085a258_18
                value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_44, True)
                value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                value_47 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsStrictEqual_117789____6dc0e5f392(state, value_45, value_46, True)
                value_48 = not (value_47)
                value_49 = value_48
                value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_49,))
                value_51 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsTruthy_134551____dbb3325bfb(state, value_50, True)
                if value_51:
                    def value_52():
                        nonlocal local_t2p_l133_93c8fd8dd5_3, local_t2p_l134_a802cd0be7_4
                        value_53 = local_t2p_l133_93c8fd8dd5_3
                        local_t2p_l140_e536a2cffc_53 = value_53
                        value_55 = local_t2p_l140_e536a2cffc_53
                        value_56 = "setState"
                        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_56,))
                        value_58 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_55, value_57, True)
                        local_t2p_l141_870182163f_58 = value_58
                        value_60 = local_t2p_l140_e536a2cffc_53
                        value_61 = local_t2p_l141_870182163f_58
                        value_62 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_60, value_61, True)
                        local_t2p_l142_7614050236_62 = value_62
                        value_64 = local_t2p_l142_7614050236_62
                        value_65 = local_t2p_l140_e536a2cffc_53
                        value_66 = local_t2p_l141_870182163f_58
                        def value_67():
                            def invoke(argument0, argument1, argument2, argument3):
                                return fn_packages_client_store_lib_index_js_t2p_c_643f045e92(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_67()
                            return _Function(fn_packages_client_store_lib_index_js_t2p_c_643f045e92, invoke, clone, state._function_code(fn_packages_client_store_lib_index_js_t2p_c_643f045e92), (state, ))
                        value_68 = value_67()
                        value_69 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "packages_client_store_lib_index_js:5505", "devFreeze", 1.0, "function devFreeze(value) {\n\treturn value;\n}", True, True, value_68, True)
                        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        value_71 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "JSON", True, True)
                        local_t2p_l143_6d81c35155_71 = value_71
                        value_73 = local_t2p_l143_6d81c35155_71
                        value_74 = "parse"
                        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_74,))
                        value_76 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_73, value_75, True)
                        local_t2p_l144_afba9a0f90_76 = value_76
                        value_78 = local_t2p_l143_6d81c35155_71
                        value_79 = local_t2p_l144_afba9a0f90_76
                        value_80 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_78, value_79, True)
                        local_t2p_l145_0cd52f4c23_80 = value_80
                        value_82 = local_t2p_l145_0cd52f4c23_80
                        value_83 = local_t2p_l143_6d81c35155_71
                        value_84 = local_t2p_l144_afba9a0f90_76
                        value_85 = local_t2p_l135_096085a258_18
                        value_86 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_85, True)
                        value_87 = _Cell(value_86)
                        value_88 = _Vector([value_87], 1)
                        local_t2p_l146_e0c98ecf34_88 = _Cell(value_88)
                        value_90 = local_t2p_l146_e0c98ecf34_88
                        value_91 = value_90
                        value_92 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_82, value_83, value_84, value_91, True)
                        value_93 = value_92
                        value_94 = _Cell(value_93)
                        value_95 = _Vector([value_94], 1)
                        local_t2p_l147_f90dc91665_95 = _Cell(value_95)
                        value_97 = local_t2p_l147_f90dc91665_95
                        value_98 = value_97
                        value_99 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_69, value_70, value_98, "devFreeze", True, True)
                        value_100 = _Cell(value_99)
                        value_101 = True
                        value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_101,))
                        value_103 = _Cell(value_102)
                        value_104 = _Vector([value_100, value_103], 2)
                        local_t2p_l148_6d4368a803_104 = _Cell(value_104)
                        value_106 = local_t2p_l148_6d4368a803_104
                        value_107 = value_106
                        value_108 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_64, value_65, value_66, value_107, True)
                        value_109 = value_108
                        return value_109
                    value_110 = value_52()
                else:
                    pass
            except _Thrown as value_17:
                if value_17.type_key == "_exception_e18b50ad06c684":
                    local_t2p_l149_a3697c3e83_110 = _Cell(value_17.value)
                    value_112 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, "console", True, True)
                    local_t2p_l150_e87f8ce08f_112 = value_112
                    value_114 = local_t2p_l150_e87f8ce08f_112
                    value_115 = "error"
                    value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_115,))
                    value_117 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_114, value_116, True)
                    local_t2p_l151_9fc4f6207a_117 = value_117
                    value_119 = local_t2p_l150_e87f8ce08f_112
                    value_120 = local_t2p_l151_9fc4f6207a_117
                    value_121 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_119, value_120, True)
                    local_t2p_l152_3241db987f_121 = value_121
                    value_123 = local_t2p_l152_3241db987f_121
                    value_124 = local_t2p_l150_e87f8ce08f_112
                    value_125 = local_t2p_l151_9fc4f6207a_117
                    def value_126():
                        nonlocal local_t2p_l133_93c8fd8dd5_3, local_t2p_l134_a802cd0be7_4
                        value_127 = "snapshot store '"
                        value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_127,))
                        value_129 = local_t2p_l134_a802cd0be7_4
                        value_130 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTemplateText_160751____a35373537a(state, value_129, True)
                        value_131 = "' rehydration failed:"
                        value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_131,))
                        value_133 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_130, value_132, True)
                        value_134 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_368837____bbfe7cf755(state, value_128, value_133, True)
                        value_135 = _Cell(value_134)
                        value_136 = local_t2p_l149_a3697c3e83_110._value if not local_t2p_l149_a3697c3e83_110._state else local_t2p_l149_a3697c3e83_110.get()
                        value_137 = _Cell(value_136)
                        value_138 = _Vector([value_135, value_137], 2)
                        local_t2p_l153_32630c5be0_138 = _Cell(value_138)
                        value_140 = local_t2p_l153_32630c5be0_138
                        value_141 = value_140
                        return value_141
                    value_142 = value_126()
                    value_143 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_123, value_124, value_125, value_142, True)
                    value_144 = value_143
                else:
                    raise
        except BaseException as value_17:
            value_16 = value_17
        if not isinstance(value_16, (_Exit, _Abort)):
            try:
                with _Unwinding(state, value_16):
                    pass
            except BaseException as value_17:
                value_16 = value_17
        if value_16 is not None:
            raise value_16
        value_145 = local_t2p_l133_93c8fd8dd5_3
        local_t2p_l154_d6377fcd0c_145 = value_145
        value_147 = local_t2p_l154_d6377fcd0c_145
        value_148 = "subscribe"
        value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_148,))
        value_150 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1268_cb6f1e379c(state, value_147, value_149, True)
        local_t2p_l155_a896252f35_150 = value_150
        value_152 = local_t2p_l154_d6377fcd0c_145
        value_153 = local_t2p_l155_a896252f35_150
        value_154 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGetProperty_39936____d99360c7f6(state, value_152, value_153, True)
        local_t2p_l156_cfe87aebb9_154 = value_154
        value_156 = local_t2p_l156_cfe87aebb9_154
        value_157 = local_t2p_l154_d6377fcd0c_145
        value_158 = local_t2p_l155_a896252f35_150
        value_159 = local_t2p_l134_a802cd0be7_4
        value_160 = _Cell(value_159)
        def value_161(capture0):
            def invoke(argument1, argument2, argument3, argument4):
                return unit_8503b917afb1.fn_packages_client_store_lib_index_js_t2p_c_6d837f9879(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
            def clone():
                value_162 = capture0._value if not capture0._state else capture0.get()
                value_163 = _storage._copy_e18b50ad06c684(value_162, True)
                value_164 = _Cell(value_163)
                return value_161(value_164)
            return _Function(unit_8503b917afb1.fn_packages_client_store_lib_index_js_t2p_c_6d837f9879, invoke, clone, state._function_code(unit_8503b917afb1.fn_packages_client_store_lib_index_js_t2p_c_6d837f9879), (state, capture0,))
        value_165 = value_161(value_160)
        value_166 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsSourceCallable_69954____a71568f8bf(state, "", 1.0, "(state) => {\n\t\ttry {\n\t\t\tlocalStorage.setItem(name, JSON.stringify(state));\n\t\t} catch (error) {\n\t\t\tconsole.error(`snapshot store '${name}' persistence failed:`, error);\n\t\t}\n\t}", False, True, value_165, True)
        value_167 = _Cell(value_166)
        value_168 = _Vector([value_167], 1)
        local_t2p_l157_50fb04dc1b_168 = _Cell(value_168)
        value_170 = local_t2p_l157_50fb04dc1b_168
        value_171 = value_170
        value_172 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsCallPropertyMember_1309_f3ec7ef216(state, value_156, value_157, value_158, value_171, True)
        value_173 = value_172
        value_174 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        raise _Return(value_174)
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_f_821727fef6 = False
def fn_packages_client_store_lib_index_js_t2p_f_821727fef6(state, local_t2p_l208_22c452a454_0, local_t2p_l209_724b6680cc_1, local_t2p_l210_0f00f135c2_2, local_t2p_l211_804722c2e7_3, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_f_821727fef6"
    if not _by_value:
        local_t2p_l208_22c452a454_0 = local_t2p_l208_22c452a454_0._value if not local_t2p_l208_22c452a454_0._state else local_t2p_l208_22c452a454_0.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_f_821727fef6, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_store_lib_index_js_t2p_f_821727fef6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_store_lib_index_js_t2p_f_821727fef6 = True
    try:
        value_5 = local_t2p_l208_22c452a454_0
        value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_7 = _Vector([], 0)
        local_t2p_l212_c44a312e45_7 = _Cell(value_7)
        value_9 = local_t2p_l212_c44a312e45_7
        value_10 = value_9
        value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_5, value_6, value_10, "fn", True, True)
        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        return value_12
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_c_af9f1fb326 = False
def fn_packages_client_store_lib_index_js_t2p_c_af9f1fb326(state, local_t2p_l257_5f50f1db47_0, local_t2p_l258_e93f55970c_1, local_t2p_l259_a965fa378c_2, local_t2p_l260_14554628c3_3, local_t2p_l261_2cf8e99793_4, local_t2p_l262_1a84a42345_5, local_t2p_l263_8a9df07565_6, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_af9f1fb326"
    if not _by_value:
        local_t2p_l257_5f50f1db47_0 = local_t2p_l257_5f50f1db47_0._value if not local_t2p_l257_5f50f1db47_0._state else local_t2p_l257_5f50f1db47_0.get()
        local_t2p_l258_e93f55970c_1 = local_t2p_l258_e93f55970c_1._value if not local_t2p_l258_e93f55970c_1._state else local_t2p_l258_e93f55970c_1.get()
        local_t2p_l259_a965fa378c_2 = local_t2p_l259_a965fa378c_2._value if not local_t2p_l259_a965fa378c_2._state else local_t2p_l259_a965fa378c_2.get()
        local_t2p_l260_14554628c3_3 = local_t2p_l260_14554628c3_3._value if not local_t2p_l260_14554628c3_3._state else local_t2p_l260_14554628c3_3.get()
        local_t2p_l261_2cf8e99793_4 = local_t2p_l261_2cf8e99793_4._value if not local_t2p_l261_2cf8e99793_4._state else local_t2p_l261_2cf8e99793_4.get()
        local_t2p_l263_8a9df07565_6 = local_t2p_l263_8a9df07565_6._value if not local_t2p_l263_8a9df07565_6._state else local_t2p_l263_8a9df07565_6.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_af9f1fb326, unit_5f3e1c5488dd
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_af9f1fb326:
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_a as unit_5f3e1c5488dd
        _linked_fn_packages_client_store_lib_index_js_t2p_c_af9f1fb326 = True
    try:
        value_8 = local_t2p_l257_5f50f1db47_0
        value_9 = local_t2p_l258_e93f55970c_1
        value_10 = local_t2p_l259_a965fa378c_2
        value_11 = local_t2p_l263_8a9df07565_6
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l260_14554628c3_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l261_2cf8e99793_4
        value_16 = _Cell(value_15)
        value_17 = unit_5f3e1c5488dd.fn_packages_client_store_lib_index_js_t2p_f_0c2e3c559a(state, value_8, value_9, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_c_064b54b899 = False
def fn_packages_client_store_lib_index_js_t2p_c_064b54b899(state, local_t2p_l287_01dde00aec_0, local_t2p_l288_8122bdc4d3_1, local_t2p_l289_4cb4af9464_2, local_t2p_l290_3751000242_3, local_t2p_l291_5809a249c8_4, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_064b54b899"
    if not _by_value:
        local_t2p_l287_01dde00aec_0 = local_t2p_l287_01dde00aec_0._value if not local_t2p_l287_01dde00aec_0._state else local_t2p_l287_01dde00aec_0.get()
        local_t2p_l288_8122bdc4d3_1 = local_t2p_l288_8122bdc4d3_1._value if not local_t2p_l288_8122bdc4d3_1._state else local_t2p_l288_8122bdc4d3_1.get()
        local_t2p_l289_4cb4af9464_2 = local_t2p_l289_4cb4af9464_2._value if not local_t2p_l289_4cb4af9464_2._state else local_t2p_l289_4cb4af9464_2.get()
        local_t2p_l291_5809a249c8_4 = local_t2p_l291_5809a249c8_4._value if not local_t2p_l291_5809a249c8_4._state else local_t2p_l291_5809a249c8_4.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_064b54b899, unit_f6e44bf2cef1
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_064b54b899:
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_8 as unit_f6e44bf2cef1
        _linked_fn_packages_client_store_lib_index_js_t2p_c_064b54b899 = True
    try:
        value_6 = local_t2p_l287_01dde00aec_0
        value_7 = local_t2p_l291_5809a249c8_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l288_8122bdc4d3_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l289_4cb4af9464_2
        value_12 = _Cell(value_11)
        value_13 = unit_f6e44bf2cef1.fn_packages_client_store_lib_index_js_t2p_f_af92778f4d(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_f_305465d73b = False
def fn_packages_client_store_lib_index_js_t2p_f_305465d73b(state, local_t2p_l362_879b73cb89_0, local_t2p_l363_609a962c3d_1, local_t2p_l364_986e6144f4_2, local_t2p_l365_dc11485d25_3, local_t2p_l366_a68c10f84e_4, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_f_305465d73b"
    if not _by_value:
        local_t2p_l362_879b73cb89_0 = local_t2p_l362_879b73cb89_0._value if not local_t2p_l362_879b73cb89_0._state else local_t2p_l362_879b73cb89_0.get()
        local_t2p_l366_a68c10f84e_4 = local_t2p_l366_a68c10f84e_4._value if not local_t2p_l366_a68c10f84e_4._state else local_t2p_l366_a68c10f84e_4.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_f_305465d73b, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_store_lib_index_js_t2p_f_305465d73b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_store_lib_index_js_t2p_f_305465d73b = True
    try:
        value_6 = local_t2p_l362_879b73cb89_0
        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6, True)
        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
        value_9 = local_t2p_l366_a68c10f84e_4
        value_10 = _Cell(value_9)
        value_11 = _Vector([value_10], 1)
        local_t2p_l367_14d9630820_11 = _Cell(value_11)
        value_13 = local_t2p_l367_14d9630820_11
        value_14 = value_13
        value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsCallSource_90938____0cd6df03c4(state, value_7, value_8, value_14, "subscribe", True, True)
        return value_15
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_c_643f045e92 = False
def fn_packages_client_store_lib_index_js_t2p_c_643f045e92(state, local_t2p_l403_6b35d8057f_0, local_t2p_l404_5f22ac6c13_1, local_t2p_l405_1e5446f27f_2, local_t2p_l406_d8306e591d_3, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_643f045e92"
    if not _by_value:
        local_t2p_l403_6b35d8057f_0 = local_t2p_l403_6b35d8057f_0._value if not local_t2p_l403_6b35d8057f_0._state else local_t2p_l403_6b35d8057f_0.get()
        local_t2p_l404_5f22ac6c13_1 = local_t2p_l404_5f22ac6c13_1._value if not local_t2p_l404_5f22ac6c13_1._state else local_t2p_l404_5f22ac6c13_1.get()
        local_t2p_l406_d8306e591d_3 = local_t2p_l406_d8306e591d_3._value if not local_t2p_l406_d8306e591d_3._state else local_t2p_l406_d8306e591d_3.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_643f045e92, unit_51fda80c043a, unit_8503b917afb1
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_643f045e92:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_7 as unit_8503b917afb1
        _linked_fn_packages_client_store_lib_index_js_t2p_c_643f045e92 = True
    try:
        value_5 = local_t2p_l404_5f22ac6c13_1
        value_6 = _Cell(value_5)
        value_7 = local_t2p_l406_d8306e591d_3
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l403_6b35d8057f_0
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l406_d8306e591d_3
        value_12 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_11, 0.0, True)
        value_13 = unit_8503b917afb1.fn_packages_client_store_lib_index_js_devFr_7b3607eda7(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_c_0b6d06d598 = False
def fn_packages_client_store_lib_index_js_t2p_c_0b6d06d598(state, local_t2p_l456_b9221b7e47_0, local_t2p_l457_5c93c63624_1, local_t2p_l458_738c2d6f83_2, local_t2p_l459_f025a8fe43_3, local_t2p_l460_9b507ad7c4_4, local_t2p_l461_2459c399db_5, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_0b6d06d598"
    if not _by_value:
        local_t2p_l456_b9221b7e47_0 = local_t2p_l456_b9221b7e47_0._value if not local_t2p_l456_b9221b7e47_0._state else local_t2p_l456_b9221b7e47_0.get()
        local_t2p_l457_5c93c63624_1 = local_t2p_l457_5c93c63624_1._value if not local_t2p_l457_5c93c63624_1._state else local_t2p_l457_5c93c63624_1.get()
        local_t2p_l458_738c2d6f83_2 = local_t2p_l458_738c2d6f83_2._value if not local_t2p_l458_738c2d6f83_2._state else local_t2p_l458_738c2d6f83_2.get()
        local_t2p_l459_f025a8fe43_3 = local_t2p_l459_f025a8fe43_3._value if not local_t2p_l459_f025a8fe43_3._state else local_t2p_l459_f025a8fe43_3.get()
        local_t2p_l461_2459c399db_5 = local_t2p_l461_2459c399db_5._value if not local_t2p_l461_2459c399db_5._state else local_t2p_l461_2459c399db_5.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_0b6d06d598, unit_1e37e264b315, unit_51fda80c043a
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_0b6d06d598:
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_5 as unit_1e37e264b315
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        _linked_fn_packages_client_store_lib_index_js_t2p_c_0b6d06d598 = True
    try:
        value_7 = local_t2p_l456_b9221b7e47_0
        value_8 = local_t2p_l457_5c93c63624_1
        value_9 = local_t2p_l461_2459c399db_5
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l458_738c2d6f83_2
        value_12 = _Cell(value_11)
        value_13 = local_t2p_l459_f025a8fe43_3
        value_14 = _Cell(value_13)
        value_15 = local_t2p_l461_2459c399db_5
        value_16 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsArg_102534____3dc14bc685(state, value_15, 0.0, True)
        value_17 = unit_1e37e264b315.fn_packages_client_store_lib_index_js_t2p_f_f5b48618de(state, value_7, value_8, value_10, value_12, value_14, value_16, True)
        return value_17
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_c_9dd8b86fe3 = False
def fn_packages_client_store_lib_index_js_t2p_c_9dd8b86fe3(state, local_t2p_l486_cac44bebe9_0, local_t2p_l487_b0a398fc1c_1, local_t2p_l488_78b76163f2_2, local_t2p_l489_42336b02b8_3, local_t2p_l490_58e23165ad_4, _by_value=False):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_9dd8b86fe3"
    if not _by_value:
        local_t2p_l486_cac44bebe9_0 = local_t2p_l486_cac44bebe9_0._value if not local_t2p_l486_cac44bebe9_0._state else local_t2p_l486_cac44bebe9_0.get()
        local_t2p_l487_b0a398fc1c_1 = local_t2p_l487_b0a398fc1c_1._value if not local_t2p_l487_b0a398fc1c_1._state else local_t2p_l487_b0a398fc1c_1.get()
        local_t2p_l488_78b76163f2_2 = local_t2p_l488_78b76163f2_2._value if not local_t2p_l488_78b76163f2_2._state else local_t2p_l488_78b76163f2_2.get()
        local_t2p_l490_58e23165ad_4 = local_t2p_l490_58e23165ad_4._value if not local_t2p_l490_58e23165ad_4._state else local_t2p_l490_58e23165ad_4.get()
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_9dd8b86fe3, unit_1e37e264b315
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_9dd8b86fe3:
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_5 as unit_1e37e264b315
        _linked_fn_packages_client_store_lib_index_js_t2p_c_9dd8b86fe3 = True
    try:
        value_6 = local_t2p_l486_cac44bebe9_0
        value_7 = local_t2p_l490_58e23165ad_4
        value_8 = _Cell(value_7)
        value_9 = local_t2p_l487_b0a398fc1c_1
        value_10 = _Cell(value_9)
        value_11 = local_t2p_l488_78b76163f2_2
        value_12 = _Cell(value_11)
        value_13 = unit_1e37e264b315.fn_packages_client_store_lib_index_js_t2p_f_d76b06a573(state, value_6, value_8, value_10, value_12, True)
        return value_13
        return None
    except _Return as returned:
        return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_e_11376950e2 = False
def fn_packages_client_store_lib_index_js_t2p_e_11376950e2(state):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_e_11376950e2"
    global _linked_fn_packages_client_store_lib_index_js_t2p_e_11376950e2, unit_1e37e264b315, unit_73e301235121
    if not _linked_fn_packages_client_store_lib_index_js_t2p_e_11376950e2:
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_5 as unit_1e37e264b315
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        _linked_fn_packages_client_store_lib_index_js_t2p_e_11376950e2 = True
    try:
        def value_1():
            def invoke(argument0, argument1, argument2, argument3):
                return unit_1e37e264b315.fn_packages_client_store_lib_index_js_t2p_c_2d197dddaa(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
            def clone():
                return value_1()
            return _Function(unit_1e37e264b315.fn_packages_client_store_lib_index_js_t2p_c_2d197dddaa, invoke, clone, state._function_code(unit_1e37e264b315.fn_packages_client_store_lib_index_js_t2p_c_2d197dddaa), (state, ))
        value_2 = value_1()
        value_3 = unit_73e301235121.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_4417b5a705(state, "packages_client_store_lib_index_js:6446", "defineStore", 1.0, "function defineStore(decl) {\n\treturn {\n\t\tspec: decl,\n\t\tcreate(scopeKey) {\n\t\t\tconst persistKey = decl.persist === void 0 ? void 0 : scopeKey === void 0 ? decl.persist : `${decl.persist}.${scopeKey}`;\n\t\t\tconst store = createSnapshotStore(decl.init(), persistKey !== void 0 ? { persist: { name: persistKey } } : void 0);\n\t\t\tconst actions = {};\n\t\t\tfor (const key of Object.keys(decl.actions)) {\n\t\t\t\tconst mutate = decl.actions[key];\n\t\t\t\tactions[key] = (...params) => {\n\t\t\t\t\tstore.update((draft) => {\n\t\t\t\t\t\tmutate(draft, ...params);\n\t\t\t\t\t});\n\t\t\t\t};\n\t\t\t}\n\t\t\treturn {\n\t\t\t\tactions,\n\t\t\t\tgetSnapshot: () => store.getSnapshot(),\n\t\t\t\tsubscribe: (fn) => store.subscribe(fn),\n\t\t\t\tstore,\n\t\t\t\tclearPersisted: () => {\n\t\t\t\t\tif (persistKey === void 0 || typeof localStorage === \"undefined\") return;\n\t\t\t\t\ttry {\n\t\t\t\t\t\tlocalStorage.removeItem(persistKey);\n\t\t\t\t\t} catch (_storageUnavailable) {}\n\t\t\t\t}\n\t\t\t};\n\t\t}\n\t};\n}", True, True, value_2, True)
        return value_3
        return None
    except _Return as returned:
        return returned.value
