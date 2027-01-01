#!/usr/bin/env bash
# Deliberately ordinary shell/awk: no external training framework.
set -euo pipefail
receipt=${1:?usage: check-receipts.sh RECEIPT_DIR}

[[ $(wc -l < "$receipt/transforms.tsv") -eq 160 ]]
[[ $(wc -l < "$receipt/observations.tsv") -eq 256000 ]]
[[ $(wc -l < "$receipt/held-out-source-map.tsv") -eq 4096 ]]
[[ $(wc -l < "$receipt/metrics.tsv") -eq 4 ]]
[[ $(wc -l < "$receipt/gates.tsv") -eq 18 ]]

# A clipped pixel must carry no confident camera brightness; an outside/cropped
# pixel must carry no source coordinate. Every unmasked observed pixel must
# have exact recorded page coordinates (truth separate from the fitted map).
awk -F '\t' '
  $1!="observation" || NF!=9 { exit 1 }
  $2<0 || $2>79 || $3<0 || $3>1 || $4<0 || $4>39 || $5<0 || $5>39 { exit 1 }
  $7==0 && ($6!=-1 || $8!=-1 || $9!=-1) { exit 1 }
  $7==1 && ($6<0 || $6>=255 || $8<0 || $8>31 || $9<0 || $9>31) { exit 1 }
  $7==2 && ($6!=255 || $8<0 || $8>31 || $9<0 || $9>31) { exit 1 }
  $7<0 || $7>2 { exit 1 }
' "$receipt/observations.tsv"

awk -F '\t' '
  $1!="gate" || NF!=4 { exit 1 }
  $2=="held_out" { h[$3]=$4 }
  $2=="train" { t[$3]=$4 }
  END {
    if (t["admitted"]!=64 || h["admitted"]!=16 ||
        h["registration_checks"]!=160 || h["registration_l1_sum"]>160 ||
        h["registration_l1_sum"]>=h["unaligned_l1_sum"] ||
        h["recovered_mark"]!=16 || h["both_clipped_unknown"]!=16 ||
        h["wrong_page_refused"]!=16 || h["all_clipped_refused"]!=16 ||
        h["forged_source_refused"]!=16) exit 1
  }
' "$receipt/gates.tsv"

awk -F '\t' '
  $1!="metric" || NF!=11 { exit 1 }
  $2=="held_out" && $3=="unaligned" { base_error=$11; base_preserved=$4 }
  $2=="held_out" && $3=="registered" {
    fit_error=$11; fit_preserved=$4; source_wrong=$10
  }
  END {
    if (!(fit_error<base_error && fit_preserved>base_preserved && source_wrong==0)) exit 1
  }
' "$receipt/metrics.tsv"

awk -F '\t' '
  $1=="fusion_sheet" { if (NF!=2) exit 1; sheets++; next }
  $1!="fusion" || NF!=7 { exit 1 }
  $2<10 || $2>26 || $3<11 || $3>25 { exit 1 }
  $4=="unknown" && ($5!=-1 || $6!=-1 || $7!=-1) { exit 1 }
  $4!="unknown" && $4!="ink" && $4!="clear" { exit 1 }
  $4!="unknown" && ($5<0 || $5>1 || $6<0 || $6>39 || $7<0 || $7>39) { exit 1 }
  $1=="fusion" { pixels++ }
  END { if (sheets!=16 || pixels!=4080) exit 1 }
' "$receipt/held-out-source-map.tsv"

echo 'Synthetic registration receipts: PASS'
