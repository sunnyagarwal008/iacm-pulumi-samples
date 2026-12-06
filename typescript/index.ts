import * as aws from "@pulumi/aws";
import * as pulumi from "@pulumi/pulumi";

const config = new pulumi.Config();
const prefix = config.get("prefix") ?? "iacm-pulumi-ts";

const bucket = new aws.s3.BucketV2("sample", {
    bucketPrefix: `${prefix}-`,
    forceDestroy: true,
    tags: { managedBy: "iacm-pulumi-sample" },
});

new aws.s3.BucketPublicAccessBlock("sample-block", {
    bucket: bucket.id,
    blockPublicAcls: true,
    blockPublicPolicy: true,
    ignorePublicAcls: true,
    restrictPublicBuckets: true,
});

new aws.s3.BucketVersioningV2("sample-versioning", {
    bucket: bucket.id,
    versioningConfiguration: { status: "Enabled" },
});

export const bucketName = bucket.id;
export const secretNote = pulumi.secret("sample-secret-output");
