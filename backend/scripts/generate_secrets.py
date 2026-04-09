#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
生成生产环境密钥
用法: python scripts/generate_secrets.py
"""
import secrets

print("=" * 60)
print("生产环境密钥生成（请保存到 .env 或环境变量）")
print("=" * 60)
print(f"\nSECRET_KEY={secrets.token_hex(32)}")
print(f"JWT_SECRET_KEY={secrets.token_hex(32)}")
print("\n" + "=" * 60)
