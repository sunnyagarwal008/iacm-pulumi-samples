import pulumi
import pulumi_aws as aws

config = pulumi.Config()
prefix = config.get("prefix") or "iacm-pulumi-py"

bucket = aws.s3.BucketV2(
    "sample",
    bucket_prefix=f"{prefix}-",
    force_destroy=True,
    tags={"managedBy": "iacm-pulumi-sample"},
)

aws.s3.BucketPublicAccessBlock(
    "sample-block",
    bucket=bucket.id,
    block_public_acls=True,
    block_public_policy=True,
    ignore_public_acls=True,
    restrict_public_buckets=True,
)

aws.s3.BucketVersioningV2(
    "sample-versioning",
    bucket=bucket.id,
    versioning_configuration=aws.s3.BucketVersioningV2VersioningConfigurationArgs(status="Enabled"),
)

pulumi.export("bucket_name", bucket.id)
pulumi.export("secret_note", pulumi.Output.secret("sample-secret-output"))
